/* Parity-word first-descent scanner v2.
 *
 * For each parity word w of length j with w[0]=1:
 *   - compute least realizer r_w mod 2^j by triangular bit-lifting (uint64, j<=62)
 *   - simulate FULL orbit of r_w until first descent below r_w (or cap)
 *   - record descent step; per-j report max + argmax word
 *
 * A "non-descending prefix" of length L means T^i(n) >= n for all i<L.
 * This measures the longest certified non-descending prefix among least
 * realizers of length-j words.
 *
 * Usage: descent_scan2 jmin jmax [nthreads] [step_cap]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>
#include <stdint.h>

#define MAXJ 40
static int JMIN, JMAX, NTHREADS;
static long long STEPCAP;
static long long HDUMP = 250;

typedef unsigned long long u64;
typedef unsigned __int128 u128;

static u64 pow3[MAXJ + 2];
static u64 pow3full[MAXJ + 2];

static inline u64 lift_realizer(u64 w, int j) {
    u64 n = 0, B = 0;
    int s = 0;
    u64 jmask = (j < 64) ? ((1ULL << j) - 1) : ~0ULL;
    for (int i = 0; i < j; i++) {
        int wi = (w >> i) & 1;
        u64 p3 = pow3[s];
        u64 mod = (1ULL << (i + 1)) - 1;
        if (i + 1 >= 64) mod = ~0ULL;
        else p3 &= mod;
        u64 base = (p3 * n + B) & mod;
        if (((base >> i) & 1) != (u64)wi) n += (1ULL << i);
        if (wi) { B = 3 * B + (1ULL << i); s++; }
        B &= jmask;
    }
    return n & jmask;
}

/* first i with T^i(n0) < n0 ; -1 if hits 1 first (still a descent for n0>1),
   0 if step cap exceeded (no descent found -> candidate!) */
static inline long long first_descent(u64 n0, long long cap) {
    if (n0 <= 1) return -1;
    u128 x = n0;
    for (long long i = 1; i <= cap; i++) {
        if ((x & 1) == 0) x >>= 1;
        else x = (3 * x + 1) >> 1;
        if (x < (u128)n0) return i;   /* includes x==1 */
    }
    return 0;
}

typedef struct {
    int j, tid;
    u64 lo, hi;          /* idx range in [0, 2^(j-1)) */
    u64 nwords;
    FILE *sf;
    long long maxd;      /* max descent step seen */
    long long maxd_te, maxd_cp; /* max descent: totally-expanding vs has-contracting-prefix */
    u64 nte, ncp;
    u64 argmax_w, argmax_r;
    u64 nodecay;         /* count with no descent within cap */
    double dsum;
    u64 dcnt;
} Job;

static void *worker(void *arg) {
    Job *jb = (Job *)arg;
    int j = jb->j;
    u64 jmask = (1ULL << j) - 1;
    jb->maxd = -1; jb->nodecay = 0;
    jb->maxd_te = -1; jb->maxd_cp = -1; jb->nte = 0; jb->ncp = 0;
    char fn[300]; snprintf(fn, sizeof fn, "hard_j%d_t%d.txt", j, jb->tid);
    jb->sf = fopen(fn, "w"); jb->dsum = 0; jb->dcnt = 0;
    for (u64 idx = jb->lo; idx < jb->hi; idx++) {
        u64 w = (1ULL | (idx << 1)) & jmask;
        u64 r = lift_realizer(w, j);
        if (r <= 1) continue;
        /* classify: totally expanding iff every prefix i has 2^i > 3^{s_i} */
        int s = 0, te = 1;
        for (int i = 0; i < j; i++) {
            if ((w >> i) & 1) s++;
            if ((u128)pow3full[s] < ((u128)1 << (i + 1))) { te = 0; break; }
        }
        if (te) jb->nte++; else jb->ncp++;
        long long d = first_descent(r, STEPCAP);
        if (d == 0) {
            jb->nodecay++;
            fprintf(stderr, "NODECAY j=%d w=%llx r=%llu\n", j,
                    (unsigned long long)w, (unsigned long long)r);
            continue;
        }
        if (d > 0) {
            jb->dcnt++; jb->dsum += (double)d;
            if (d > jb->maxd) { jb->maxd = d; jb->argmax_w = w; jb->argmax_r = r; }
            if (te) { if (d > jb->maxd_te) jb->maxd_te = d; }
            else    { if (d > jb->maxd_cp) jb->maxd_cp = d; }
            if (d >= HDUMP && jb->sf) fprintf(jb->sf, "%lld %llx %llu\n",
                    d, (unsigned long long)w, (unsigned long long)r);
        }
    }
    if (jb->sf) fclose(jb->sf);
    return NULL;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s jmin jmax [nthreads] [stepcap]\n", argv[0]); return 1; }
    JMIN = atoi(argv[1]); JMAX = atoi(argv[2]);
    NTHREADS = argc > 3 ? atoi(argv[3]) : 8;
    STEPCAP = argc > 4 ? atoll(argv[4]) : 2000000;
    if (argc > 5) HDUMP = atoll(argv[5]);
    if (NTHREADS > 256) NTHREADS = 256;
    pow3[0] = 1; pow3full[0]=1;
    for (int i = 1; i <= MAXJ + 1; i++) { pow3[i] = pow3[i-1] * 3ULL; pow3full[i]=pow3full[i-1]*3ULL; }
    for (int j = JMIN; j <= JMAX; j++) {
        if (j > MAXJ || j < 2) { fprintf(stderr, "bad j\n"); break; }
        u64 nwords = 1ULL << (j - 1);
        pthread_t th[256]; Job jobs[256];
        u64 per = nwords / NTHREADS;
        u64 rem = nwords % NTHREADS;
        u64 cur = 0;
        for (int t = 0; t < NTHREADS; t++) {
            u64 cnt = per + (t < (int)rem ? 1 : 0);
            jobs[t].j = j; jobs[t].tid = t;
            jobs[t].lo = cur; jobs[t].hi = cur + cnt; jobs[t].nwords = cnt;
            cur += cnt;
            pthread_create(&th[t], NULL, worker, &jobs[t]);
        }
        long long gmax = -1; u64 gw=0, gr=0; u64 gnodecay=0; double gsum=0; u64 gcnt=0;
        long long mte=-1,mcp=-1; u64 nte=0,ncp=0;
        for (int t = 0; t < NTHREADS; t++) {
            pthread_join(th[t], NULL);
            if (jobs[t].maxd > gmax) { gmax = jobs[t].maxd; gw = jobs[t].argmax_w; gr = jobs[t].argmax_r; }
            if (jobs[t].maxd_te > mte) mte = jobs[t].maxd_te;
            if (jobs[t].maxd_cp > mcp) mcp = jobs[t].maxd_cp;
            nte += jobs[t].nte; ncp += jobs[t].ncp;
            gnodecay += jobs[t].nodecay; gsum += jobs[t].dsum; gcnt += jobs[t].dcnt;
        }
        printf("j=%2d words=%llu max=%lld | TEmax=%lld(n=%llu) CPmax=%lld(n=%llu) | nodecay=%llu avg=%.2f\n",
               j, (unsigned long long)nwords, gmax, mte, (unsigned long long)nte,
               mcp, (unsigned long long)ncp,
               (unsigned long long)gnodecay, gcnt ? gsum/gcnt : 0.0);
        fflush(stdout);
    }
    return 0;
}
