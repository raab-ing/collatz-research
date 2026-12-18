/*
 * orbit25.c -- lane b3-h25 (2026-12-08).  Extension of audit-g33-b3h24/orbit24.c to 6 <= H <= 28.
 *
 * Same definitions and the same rigorous rounding as orbit24.c (see that file's header):
 *   q(c) = (c-1)/2^c;  Phi^cap_c(t) = max(|sum_{a=0}^{c-2} e(2^a t)|/(c-1), 2^-16) for 3<=c<=16,
 *   Phi^cap_c = 1 otherwise;  cf_h = 1 for h >= H-1;
 *   cf_h(X) = 1 - sum_{d=2}^{H-h} q(d)(1 - Phi^cap_d(X/2^{h+d}) cf_{h+d}(9X));
 *   xc_{c,o}(X) = Phi^cap_c(X/2^o) cf_o(9X), 2 <= c <= H, 1 <= o <= c;
 *   orbit m_k = 9^k s mod 2^H, k < L = 2^{H-3};  v_k = upper bound of P*xc(m_k) plus 1, capped at P;
 *   mu = mean(v)/P, rg = range of Q(k) = sum_{j<k}(v_j/P - mu), k = 0..L (Lemma 13.11(4));
 *   q^(H) = sum q(c) mu_{c,o}/4 + (H^2+3H+4)/2^{H+2} (tail added by the checker),
 *   D^(H) = sum q(c) rg_{c,o}.
 *
 * Changes against orbit24.c, all forced by H > 24:
 *  (1) trig table resolution NB = max(24, H): add_angle needs b <= NB for angles X/2^b, b <= H.
 *      The table is cos(2 pi i / 2^NB), 0 <= i <= 2^{NB-2}, enclosed with mpfr_cospi (argument
 *      i/2^{NB-1} exact in 64 bits since i < 2^26), directed rounding, as before.
 *  (2) cf savings: the term (d-1)(P-prod) 2^{SH-d} is exact for d <= SH = 24 (as before); for d > SH
 *      (only possible when H >= 26) it is floored, ((d-1)(P-prod)) >> (d-SH).  Flooring savings
 *      can only increase cf, so cfU_h >= P cf_h still holds.  Total savings <= P 2^SH sum (d-1)/2^d
 *      = 2^62 < 2^63.
 *  (3) crossing weights w_c = (c-1) 2^{H-c} (denominator 2^H, exact for every c <= H); q and D
 *      numerators and the class sums Sv are __int128.
 *  (4) v is stored in orbit order (pos[j] = k with 9^k s = 8j+s), so the range pass is sequential.
 *  (5) OpenMP over j.  Every j is computed independently with integer arithmetic and all
 *      reductions are done serially, so the output is bit-identical for any thread count.
 * For H <= 24 the output is identical to orbit24.c (same table, same savings, same rationals);
 * this is checked by the lane's validation runs.
 *
 * Overflow (H <= 28): |re|,|im| <= 15*2^38 < 2^42; R2 < 2^85 (u128); savings < 2^63 (above);
 *   Sv <= L P <= 2^63 (i128); L*T_k <= 2^{2(H-3)+38} <= 2^88; w (mx-mn) <= 2^{28+88}; summed over
 *   <= H^2 < 2^10 pairs: < 2^126 (i128).  9X < 9*2^28 < 2^32 (uint32).
 *
 * Usage: ./orbit25 H s      (OMP_NUM_THREADS controls threads)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <mpfr.h>
#include <omp.h>

typedef __int128 i128;
typedef unsigned __int128 u128;

#define PB 38
static int SH = 24;   /* savings denominator 2^SH (env ORBIT_SH, validation only) */
static const int64_t P = ((int64_t)1) << PB;
static int NB;
static int64_t QT;
static int64_t *Clo, *Chi;

static void die(const char *m) { fprintf(stderr, "FATAL: %s\n", m); exit(1); }

static void build_table(void) {
    size_t n = (size_t)QT + 1;
    Clo = malloc(n * sizeof(int64_t));
    Chi = malloc(n * sizeof(int64_t));
    if (!Clo || !Chi) die("alloc table");
    int bad = 0;
#pragma omp parallel reduction(|:bad)
    {
        mpfr_t x, y;
        mpfr_init2(x, 64);
        mpfr_init2(y, 64);
#pragma omp for schedule(static)
        for (size_t i = 0; i < n; i++) {
            if (mpfr_set_ui(x, (unsigned long)i, MPFR_RNDN) != 0) bad |= 1;
            if (mpfr_div_2ui(x, x, NB - 1, MPFR_RNDN) != 0) bad |= 1;
            mpfr_cospi(y, x, MPFR_RNDD);
            if (mpfr_mul_2ui(y, y, PB, MPFR_RNDN) != 0) bad |= 1;
            Clo[i] = mpfr_get_si(y, MPFR_RNDD);
            mpfr_cospi(y, x, MPFR_RNDU);
            if (mpfr_mul_2ui(y, y, PB, MPFR_RNDN) != 0) bad |= 1;
            Chi[i] = mpfr_get_si(y, MPFR_RNDU);
            if (Clo[i] > Chi[i] || Chi[i] - Clo[i] > 2) bad |= 2;
        }
        mpfr_clear(x);
        mpfr_clear(y);
    }
    if (bad & 1) die("mpfr inexact");
    if (bad & 2) die("table enclosure");
    if (Clo[0] != P || Chi[0] != P) die("cos 0");
    if (Clo[QT] != 0 || Chi[QT] != 0) die("cos pi/2");
}

typedef struct { int64_t rl, rh, il, ih; } Acc;

/* add e(X / 2^b) to acc (b may be <= 0, then e(.) = 1); requires b <= NB */
static inline void add_angle(Acc *a, uint32_t X, int b) {
    if (b <= 0) { a->rl += P; a->rh += P; return; }
    uint32_t r = (X & ((1u << b) - 1u)) << (NB - b);
    uint32_t qd = r >> (NB - 2);
    uint32_t t = r & (uint32_t)(QT - 1);
    int64_t cl = Clo[t], ch = Chi[t];          /* cos(phi) */
    int64_t sl = Clo[QT - t], sh = Chi[QT - t]; /* sin(phi) = cos(pi/2 - phi) */
    switch (qd) {
    case 0: a->rl += cl; a->rh += ch; a->il += sl; a->ih += sh; break;
    case 1: a->rl -= sh; a->rh -= sl; a->il += cl; a->ih += ch; break;
    case 2: a->rl -= ch; a->rh -= cl; a->il -= sh; a->ih -= sl; break;
    default: a->rl += sl; a->rh += sh; a->il -= ch; a->ih -= cl; break;
    }
}

static inline u128 sq(int64_t v) { u128 a = (u128)(v < 0 ? -(i128)v : (i128)v); return a * a; }

static inline uint64_t ceil_sqrt(u128 N) {
    double g = sqrt((double)(uint64_t)(N >> 64) * 18446744073709551616.0 + (double)(uint64_t)N);
    uint64_t r = (uint64_t)g;
    while ((u128)r * r < N) r++;
    while (r > 0 && (u128)(r - 1) * (r - 1) >= N) r--;
    return r;
}

static inline int64_t phi_up(const Acc *a, int nt) {
    u128 r2 = (sq(a->rl) > sq(a->rh) ? sq(a->rl) : sq(a->rh)) +
              (sq(a->il) > sq(a->ih) ? sq(a->il) : sq(a->ih));
    uint64_t rt = ceil_sqrt(r2);
    int64_t p = (int64_t)((rt + (uint64_t)nt - 1) / (uint64_t)nt);
    if (p < (P >> 16)) p = P >> 16;
    if (p > P) p = P;
    return p;
}

static void print_i128(FILE *f, i128 v) {
    char buf[64]; int n = 0; int neg = v < 0; u128 u = neg ? (u128)(-v) : (u128)v;
    if (u == 0) buf[n++] = '0';
    while (u) { buf[n++] = '0' + (int)(u % 10); u /= 10; }
    if (neg) fputc('-', f);
    while (n) fputc(buf[--n], f);
}

int main(int argc, char **argv) {
    if (argc != 3) die("usage: orbit25 H s");
    int H = atoi(argv[1]);
    uint32_t s = (uint32_t)atoi(argv[2]);
    if (H < 6 || H > 28) die("H out of range");
    if (!(s == 1 || s == 3 || s == 5 || s == 7)) die("s");
    NB = H > 24 ? H : 24;
    if (getenv("ORBIT_NB")) { int nb = atoi(getenv("ORBIT_NB")); if (nb < NB || nb > 28) die("ORBIT_NB"); NB = nb; }
    if (getenv("ORBIT_SH")) { int sh = atoi(getenv("ORBIT_SH")); if (sh < 8 || sh > 24) die("ORBIT_SH"); SH = sh; }
    QT = ((int64_t)1) << (NB - 2);
    const uint32_t mask = (uint32_t)((((uint64_t)1) << H) - 1u);
    const int64_t L = ((int64_t)1) << (H - 3);

    build_table();

    uint32_t *nj = malloc((size_t)L * sizeof(uint32_t));
    uint32_t *pos = malloc((size_t)L * sizeof(uint32_t));
    uint8_t *seen = calloc((size_t)L, 1);
    if (!nj || !pos || !seen) die("alloc orbit");
    for (int64_t j = 0; j < L; j++) {
        uint32_t X = 8u * (uint32_t)j + s;
        uint32_t Y = (9u * X) & mask;
        if ((Y & 7u) != s) die("class");
        nj[j] = (Y - s) >> 3;
    }
    uint32_t x = s;
    for (int64_t k = 0; k < L; k++) {
        uint32_t j = (x - s) >> 3;
        if ((x & 7u) != s || seen[j]) die("orbit not a permutation of the class");
        seen[j] = 1;
        pos[j] = (uint32_t)k;
        x = (9u * x) & mask;
    }
    if (x != s) die("orbit does not close");
    free(seen);
    { uint64_t y = 9; for (int i = 0; i < H - 4; i++) y = (y * y) & mask; if (y == 1) die("order too small"); }

    int64_t **cf = calloc((size_t)H + 1, sizeof(int64_t *));
    for (int h = 1; h <= H - 2; h++) { cf[h] = calloc((size_t)L, sizeof(int64_t)); if (!cf[h]) die("alloc cf"); }

    int bad = 0;
    for (int B = H; B >= 3; B--) {
        if (B <= H - 2) {
#pragma omp parallel for schedule(static) reduction(|:bad)
            for (int64_t j = 0; j < L; j++) {
                int64_t sv = cf[B][j];
                if (sv < 0) bad |= 1;
                int64_t c = P - (sv >> SH);
                if (c < 0 || c > P) bad |= 2;
                cf[B][j] = c;
            }
            if (bad) die("cf finalize");
        }
#pragma omp parallel for schedule(static) reduction(|:bad)
        for (int64_t j = 0; j < L; j++) {
            int64_t nx = (B >= H - 1) ? P : cf[B][nj[j]];   /* cf_B(9X) */
            uint32_t X = 8u * (uint32_t)j + s;
            Acc a = {0, 0, 0, 0};
            add_angle(&a, X, B);            /* a = 0 */
            for (int d = 2; d <= B - 1; d++) {
                int h = B - d;
                int64_t prod;
                if (d >= 3 && d <= 16) {
                    add_angle(&a, X, B - (d - 2)); /* a = d-2 */
                    int64_t pu = phi_up(&a, d - 1);
                    prod = (int64_t)(((i128)pu * nx + (P - 1)) >> PB);
                } else {
                    prod = nx;
                }
                if (prod < 0 || prod > P) bad |= 4;
                int64_t t = (int64_t)(d - 1) * (P - prod);
                cf[h][j] += (d <= SH) ? (t << (SH - d)) : (t >> (d - SH));
            }
        }
        if (bad) die("prod range");
    }
    for (int h = 1; h <= 2 && h <= H - 2; h++) {
        for (int64_t j = 0; j < L; j++) {
            int64_t sv = cf[h][j];
            if (sv < 0) die("neg sav");
            int64_t c = P - (sv >> SH);
            if (c < 0 || c > P) die("cf range");
            cf[h][j] = c;
        }
    }

    i128 qnum = 0, Dnum = 0;   /* q_main = qnum / 2^{H+2+(H-3)+PB};  D = Dnum / 2^{H+(H-3)+PB} */
    int64_t wsum_c = 0;
    int64_t *v = malloc((size_t)L * sizeof(int64_t) * 16);
    if (!v) die("alloc v");
    for (int o = 1; o <= H; o++) {
        int64_t w[16];
        memset(w, 0, sizeof w);
        for (int c = 2; c <= H; c++) {
            if (c < o) continue;
            if (c == 2 || c >= 17) w[0] += (int64_t)(c - 1) << (H - c);
        }
        int cs = o > 3 ? o : 3;
        int cmx = H < 16 ? H : 16;
        int ncls = (cs <= cmx) ? (cmx - cs + 1) : 0;
        for (int i = 0; i < ncls; i++) w[1 + i] = (int64_t)(cs + i - 1) << (H - (cs + i));
        int nslot = 1 + ncls;
#pragma omp parallel for schedule(static)
        for (int64_t j = 0; j < L; j++) {
            int64_t nx = (o >= H - 1) ? P : cf[o][nj[j]];   /* cf_o(9X) */
            int64_t *vj = v + (size_t)pos[j] * 16;
            int64_t t1 = nx + 1; if (t1 > P) t1 = P;
            vj[0] = t1;
            if (ncls > 0) {
                uint32_t X = 8u * (uint32_t)j + s;
                Acc a = {0, 0, 0, 0};
                add_angle(&a, X, o); /* a = 0 */
                for (int c = 3; c <= cmx; c++) {
                    add_angle(&a, X, o - (c - 2));
                    if (c < cs) continue;
                    int64_t pu = phi_up(&a, c - 1);
                    int64_t pr = (int64_t)(((i128)pu * nx + (P - 1)) >> PB) + 1;
                    if (pr > P) pr = P;
                    vj[1 + (c - cs)] = pr;
                }
            }
        }
        i128 Sv[16], T[16], mx[16], mn[16];
        for (int i = 0; i < nslot; i++) { Sv[i] = 0; T[i] = 0; mx[i] = 0; mn[i] = 0; }
        for (int64_t k = 0; k < L; k++) {
            const int64_t *vk = v + (size_t)k * 16;
            for (int i = 0; i < nslot; i++) Sv[i] += vk[i];
        }
        for (int64_t k = 1; k <= L; k++) {
            const int64_t *vk = v + (size_t)(k - 1) * 16;
            for (int i = 0; i < nslot; i++) {
                T[i] += vk[i];
                i128 val = (i128)L * T[i] - (i128)k * Sv[i];
                if (val > mx[i]) mx[i] = val;
                if (val < mn[i]) mn[i] = val;
            }
        }
        for (int i = 0; i < nslot; i++) {
            if (T[i] != Sv[i]) die("closure");
            if (w[i] == 0) continue;
            qnum += (i128)w[i] * Sv[i];
            Dnum += (i128)w[i] * (mx[i] - mn[i]);
        }
        for (int c = 2; c <= H; c++) if (c >= o) wsum_c += (int64_t)(c - 1) << (H - c);
    }
    int64_t chk = 0;
    for (int c = 2; c <= H; c++) chk += (int64_t)c * ((int64_t)(c - 1) << (H - c));
    if (chk != wsum_c) die("weight check");

    int q_den_log2 = H + 2 + (H - 3) + PB;
    int D_den_log2 = H + (H - 3) + PB;
    long double qd = (long double)qnum / powl(2.0L, q_den_log2);
    long double Dd = (long double)Dnum / powl(2.0L, D_den_log2);
    printf("{\"H\": %d, \"s\": %u, \"PB\": %d, \"NB\": %d, \"SH\": %d, \"qmain_num\": \"", H, s, PB, NB, SH);
    print_i128(stdout, qnum);
    printf("\", \"qmain_den_log2\": %d, \"D_num\": \"", q_den_log2);
    print_i128(stdout, Dnum);
    printf("\", \"D_den_log2\": %d, \"wsum\": %lld, \"qmain_approx\": %.10Lf, \"D_approx\": %.8Lf}\n",
           D_den_log2, (long long)wsum_c, qd, Dd);
    return 0;
}
