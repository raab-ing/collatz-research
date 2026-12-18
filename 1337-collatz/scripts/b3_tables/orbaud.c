/*
 * orbaud.c -- audit lane audit-b3h25 (2026-12-08).  Independent rigorous upper bounds for the
 * B3.6 orbit tables (Lemma 13.11(4) form), written from the definitions (B3 report 5.1, Lau (11.1),
 * Def. 11.6 / p.43, Lemma 13.11(4)); NOT derived from orbit24.c / orbit25.c.
 *
 *   Phi^cap_c(t) = max(|sum_{a=0}^{c-2} e(2^a t)|/(c-1), 2^-16) for 3 <= c <= 16, = 1 otherwise;
 *   cf_h = 1 (h >= H-1),  cf_h(X) = 1 - sum_{d=2}^{H-h} q(d) (1 - Phi^cap_d(X/2^{h+d}) cf_{h+d}(9X));
 *   xc_{c,o}(X) = Phi^cap_c(X/2^o) cf_o(9X),  2 <= c <= H, 1 <= o <= c;  q(d) = (d-1)/2^d.
 *   Sequence f_k = xc(X_k) + 2^-38 (perturbation), capped at 1, along X_k = 9^k s mod 2^H, k < L = 2^{H-3}.
 *   Output per (o, slot): S = sum_k v_k and R = max_k (L T_k - k S) - min_k (L T_k - k S), k = 0..L,
 *   T_k = sum_{j<k} v_j, in units of 2^-40; combine.py forms q_main and D exactly.
 *
 * Design choices that differ from orbit24/25 on purpose:
 *  - arrays indexed by orbit position k (9 X_k = X_{k+1}), so cf_{h+d}(9X) is cf[h+d][k+1];
 *  - trig: e(i/2^28) = TA[i>>14] * TB[i & 16383] by interval complex multiplication of 2^-62 enclosures
 *    (trigbase.py: Machin pi + fixed-point Taylor with lower/upper chains), rounded outward to 2^-40;
 *    no MPFR, no full-size table;
 *  - scale 2^-40, perturbation 4 units = 2^-38;
 *  - cf computed level by level (h descending), each saving term floored separately
 *    (sum of floors <= floor of sum, so cf rounds up);
 *  - crossing stage in two passes (sums, then ranges), no stored v.
 * Every value is an upper bound: angles enclosed outward; |S| <= sqrt(max(rl^2,rh^2)+max(il^2,ih^2)),
 * integer ceil sqrt; every product rounded up; savings floored.  No float decides any value
 * (sqrtl is only a starting guess for the exact integer ceil sqrt).
 *
 * Usage: ./orbaud H s   (6 <= H <= 28, s in {1,3,5,7}); OMP_NUM_THREADS sets threads (output is
 * independent of the thread count: fixed chunks, serial reductions).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <omp.h>

typedef __int128 i128;
typedef unsigned __int128 u128;

#define KB 40
#define PERT 4
#define NCHUNK 64
#define MAXSLOT 512
static const int64_t P = ((int64_t)1) << KB;

typedef struct { int64_t cl, ch, sl, sh; } Iv;
static Iv TA[1 << 14], TB[1 << 14];
typedef struct { int64_t rl, rh, il, ih; } E40;

static void die(const char *m) { fprintf(stderr, "FATAL: %s\n", m); exit(1); }

static inline i128 fl_shift(i128 x, int s) {
    if (x >= 0) return x >> s;
    i128 m = -x;
    return -((m + ((((i128)1) << s) - 1)) >> s);
}
static inline i128 ce_shift(i128 x, int s) { return -fl_shift(-x, s); }

static inline void imul(int64_t a1, int64_t a2, int64_t b1, int64_t b2, i128 *lo, i128 *hi) {
    i128 p[4] = {(i128)a1 * b1, (i128)a1 * b2, (i128)a2 * b1, (i128)a2 * b2};
    i128 mn = p[0], mx = p[0];
    for (int i = 1; i < 4; i++) { if (p[i] < mn) mn = p[i]; if (p[i] > mx) mx = p[i]; }
    *lo = mn; *hi = mx;
}

/* enclosure of e(i/2^28), 0 <= i < 2^28, at scale 2^-40 */
static inline E40 ev(uint32_t i) {
    const Iv *A = &TA[i >> 14], *B = &TB[i & 16383u];
    i128 l1, h1, l2, h2, l3, h3, l4, h4;
    imul(A->cl, A->ch, B->cl, B->ch, &l1, &h1);
    imul(A->sl, A->sh, B->sl, B->sh, &l2, &h2);
    imul(A->cl, A->ch, B->sl, B->sh, &l3, &h3);
    imul(A->sl, A->sh, B->cl, B->ch, &l4, &h4);
    E40 e;
    e.rl = (int64_t)fl_shift(l1 - h2, 124 - KB);
    e.rh = (int64_t)ce_shift(h1 - l2, 124 - KB);
    e.il = (int64_t)fl_shift(l3 + l4, 124 - KB);
    e.ih = (int64_t)ce_shift(h3 + h4, 124 - KB);
    return e;
}

/* enclosure of e(X / 2^b); b <= 0 gives exactly 1 */
static inline E40 ang(uint32_t X, int b) {
    if (b <= 0) { E40 e = {P, P, 0, 0}; return e; }
    uint32_t r = (b == 32) ? X : (X & ((1u << b) - 1u));
    return ev(r << (28 - b));
}

static inline uint64_t ceil_sqrt(u128 N) {
    long double g = sqrtl((long double)N);
    uint64_t r = (uint64_t)g;
    while ((u128)r * r < N) r++;
    while (r > 0 && (u128)(r - 1) * (r - 1) >= N) r--;
    return r;
}

static inline int64_t absmax(int64_t a, int64_t b) {
    int64_t x = a < 0 ? -a : a, y = b < 0 ? -b : b;
    return x > y ? x : y;
}

/* upper bound of P * Phi^cap for a sum of n unit vectors enclosed by acc, 2 <= n <= 15 */
static inline int64_t phi_up(int64_t rl, int64_t rh, int64_t il, int64_t ih, int n) {
    u128 ar = (u128)absmax(rl, rh), ai = (u128)absmax(il, ih);
    uint64_t r = ceil_sqrt(ar * ar + ai * ai);
    int64_t p = (int64_t)((r + (uint64_t)n - 1) / (uint64_t)n);
    if (p < (P >> 16)) p = P >> 16;
    if (p > P) p = P;
    return p;
}

static inline int64_t mul_up(int64_t a, int64_t b) {   /* ceil(a b / P), a, b in [0, P] */
    return (int64_t)(((i128)a * b + (P - 1)) >> KB);
}

static int H, NS;
static uint32_t s0;
static int64_t L;
static uint32_t *Xs;
static int64_t **cf;
static int slot_o[MAXSLOT], slot_c[MAXSLOT];   /* slot_c = 0: Phi = 1 group */
static int slot_first[40];                      /* first slot of o */

/* all slot values at orbit position k */
static void slot_values(int64_t k, int64_t *v) {
    uint32_t X = Xs[k];
    int64_t k1 = (k + 1 == L) ? 0 : k + 1;
    E40 E[40];
    for (int b = 1; b <= H; b++) E[b] = ang(X, b);
    int idx = 0;
    for (int o = 1; o <= H; o++) {
        int64_t cfn = (o >= H - 1) ? P : cf[o][k1];
        if (idx < NS && slot_o[idx] == o && slot_c[idx] == 0) {
            int64_t t = cfn + PERT;
            v[idx++] = t > P ? P : t;
        }
        int64_t rl = E[o].rl, rh = E[o].rh, il = E[o].il, ih = E[o].ih;
        int cmx = H < 16 ? H : 16;
        for (int c = 3; c <= cmx; c++) {
            int b = o - (c - 2);
            if (b <= 0) { rl += P; rh += P; }
            else { rl += E[b].rl; rh += E[b].rh; il += E[b].il; ih += E[b].ih; }
            if (c < o) continue;
            if (idx >= NS || slot_o[idx] != o || slot_c[idx] != c) die("slot order");
            int64_t ph = phi_up(rl, rh, il, ih, c - 1);
            int64_t t = mul_up(ph, cfn) + PERT;
            v[idx++] = t > P ? P : t;
        }
    }
    if (idx != NS) die("slot count");
}

static void print_i128(FILE *f, i128 v) {
    char buf[64]; int n = 0; int neg = v < 0; u128 u = neg ? (u128)(-v) : (u128)v;
    if (u == 0) buf[n++] = '0';
    while (u) { buf[n++] = '0' + (int)(u % 10); u /= 10; }
    if (neg) fputc('-', f);
    while (n) fputc(buf[--n], f);
}

int main(int argc, char **argv) {
    if (argc != 3) die("usage: orbaud H s");
    H = atoi(argv[1]);
    s0 = (uint32_t)atoi(argv[2]);
    if (H < 6 || H > 28) die("H range");
    if (!(s0 == 1 || s0 == 3 || s0 == 5 || s0 == 7)) die("s");
    L = ((int64_t)1) << (H - 3);
    const uint32_t mask = (uint32_t)((((uint64_t)1) << H) - 1u);

    /* trig base tables */
    FILE *tf = fopen("trigbase.txt", "r");
    if (!tf) die("trigbase.txt");
    for (int i = 0; i < 2 * (1 << 14); i++) {
        long long a, b, c, d;
        if (fscanf(tf, "%lld %lld %lld %lld", &a, &b, &c, &d) != 4) die("trigbase read");
        Iv *t = i < (1 << 14) ? &TA[i] : &TB[i - (1 << 14)];
        t->cl = a; t->ch = b; t->sl = c; t->sh = d;
        if (a > b || c > d || b - a > 2 || d - c > 2) die("trigbase enclosure");
        if (b > (1LL << 62) + 2 || a < -(1LL << 62) - 2 || d > (1LL << 62) + 2 || c < -(1LL << 62) - 2) die("trigbase size");
    }
    fclose(tf);

    /* orbit in order */
    Xs = malloc((size_t)L * sizeof(uint32_t));
    if (!Xs) die("alloc Xs");
    uint32_t x = s0;
    for (int64_t k = 0; k < L; k++) {
        if ((x & 7u) != s0) die("class");
        Xs[k] = x;
        x = (uint32_t)(((uint64_t)9 * x) & mask);
    }
    if (x != s0) die("orbit does not close at L");
    if (Xs[L / 2] == s0) die("order < L");

    /* cf levels h = 1 .. H-2 */
    cf = calloc((size_t)H + 1, sizeof(int64_t *));
    for (int h = 1; h <= H - 2; h++) { cf[h] = malloc((size_t)L * sizeof(int64_t)); if (!cf[h]) die("alloc cf"); }
    for (int h = H - 2; h >= 1; h--) {
        int bad = 0;
#pragma omp parallel for schedule(static) reduction(| : bad)
        for (int64_t k = 0; k < L; k++) {
            uint32_t X = Xs[k];
            int64_t k1 = (k + 1 == L) ? 0 : k + 1;
            int64_t sav = 0, rl = 0, rh = 0, il = 0, ih = 0;
            for (int d = 2; d <= H - h; d++) {
                int B = h + d;
                int64_t cfn = (B >= H - 1) ? P : cf[B][k1];
                int64_t prod;
                if (d <= 16) {
                    E40 e = ang(X, B);      /* term a = d-2 of Phi_d(X/2^{h+d}): e(X/2^{h+2}) ... e(X/2^{h+d}) */
                    rl += e.rl; rh += e.rh; il += e.il; ih += e.ih;
                }
                if (d == 2 || d >= 17) prod = cfn;
                else prod = mul_up(phi_up(rl, rh, il, ih, d - 1), cfn);
                if (prod < 0 || prod > P) bad |= 1;
                sav += ((int64_t)(d - 1) * (P - prod)) >> d;
            }
            int64_t c = P - sav;
            if (sav < 0 || c < 0 || c > P) bad |= 2;
            cf[h][k] = c;
        }
        if (bad) die("cf range");
    }

    /* slots */
    NS = 0;
    for (int o = 1; o <= H; o++) {
        slot_first[o] = NS;
        int grp = 0;
        for (int c = (o > 2 ? o : 2); c <= H; c++) if (c == 2 || c >= 17) grp = 1;
        if (grp) { slot_o[NS] = o; slot_c[NS] = 0; NS++; }
        int cmx = H < 16 ? H : 16;
        for (int c = (o > 3 ? o : 3); c <= cmx; c++) { slot_o[NS] = o; slot_c[NS] = c; NS++; }
    }
    if (NS > MAXSLOT) die("slots");

    /* pass 1: chunk sums */
    i128 (*csum)[MAXSLOT] = calloc(NCHUNK, sizeof(*csum));
    if (!csum) die("alloc csum");
    const int64_t CH = (L + NCHUNK - 1) / NCHUNK;
#pragma omp parallel for schedule(dynamic, 1)
    for (int ch = 0; ch < NCHUNK; ch++) {
        int64_t v[MAXSLOT];
        int64_t a = ch * CH < L ? ch * CH : L, b = a + CH < L ? a + CH : L;
        for (int64_t k = a; k < b; k++) {
            slot_values(k, v);
            for (int i = 0; i < NS; i++) csum[ch][i] += v[i];
        }
    }
    i128 S[MAXSLOT];
    for (int i = 0; i < NS; i++) { S[i] = 0; for (int ch = 0; ch < NCHUNK; ch++) S[i] += csum[ch][i]; }

    /* pass 2: ranges of L T_k - k S, k = 0..L */
    i128 (*cmx)[MAXSLOT] = calloc(NCHUNK, sizeof(*cmx));
    i128 (*cmn)[MAXSLOT] = calloc(NCHUNK, sizeof(*cmn));
    i128 (*cend)[MAXSLOT] = calloc(NCHUNK, sizeof(*cend));
    if (!cmx || !cmn || !cend) die("alloc pass2");
#pragma omp parallel for schedule(dynamic, 1)
    for (int ch = 0; ch < NCHUNK; ch++) {
        int64_t v[MAXSLOT];
        i128 T[MAXSLOT];
        int64_t a = ch * CH < L ? ch * CH : L, b = a + CH < L ? a + CH : L;   /* empty chunks sit at k = L (value 0) */
        for (int i = 0; i < NS; i++) {
            T[i] = 0;
            for (int c2 = 0; c2 < ch; c2++) T[i] += csum[c2][i];
            i128 val = (i128)L * T[i] - (i128)a * S[i];   /* value at k = a */
            cmx[ch][i] = val; cmn[ch][i] = val;
        }
        for (int64_t k = a; k < b; k++) {
            slot_values(k, v);
            for (int i = 0; i < NS; i++) {
                T[i] += v[i];
                i128 val = (i128)L * T[i] - (i128)(k + 1) * S[i];
                if (val > cmx[ch][i]) cmx[ch][i] = val;
                if (val < cmn[ch][i]) cmn[ch][i] = val;
            }
        }
        for (int i = 0; i < NS; i++) cend[ch][i] = T[i];
    }
    printf("{\"prog\": \"orbaud\", \"H\": %d, \"s\": %u, \"KB\": %d, \"PERT\": %d, \"L\": %lld, \"slots\": [",
           H, s0, KB, PERT, (long long)L);
    for (int i = 0; i < NS; i++) {
        i128 mx = 0, mn = 0;   /* k = 0 value is 0 */
        for (int ch = 0; ch < NCHUNK; ch++) {
            if (cmx[ch][i] > mx) mx = cmx[ch][i];
            if (cmn[ch][i] < mn) mn = cmn[ch][i];
        }
        if (cend[NCHUNK - 1][i] != S[i]) die("closure");
        printf("%s[%d, %d, \"", i ? ", " : "", slot_o[i], slot_c[i]);
        print_i128(stdout, S[i]);
        printf("\", \"");
        print_i128(stdout, mx - mn);
        printf("\"]");
    }
    printf("]}\n");
    return 0;
}
