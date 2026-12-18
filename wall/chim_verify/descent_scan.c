/* Parity-word descent scanner.
 *
 * For each parity word w of length j with w[0]=1 (odd Collatz start):
 *   - compute least realizer r_w mod 2^j by triangular bit-lifting (uint64, j<=62)
 *   - simulate shortcut orbit of r_w; record first descent step (T^i(r_w) < r_w)
 *   - flag words where r_w survives all j steps without descending and != 1
 *
 * Output: per-j counts + survivor words (bitmask hex) to stdout/file.
 * Usage: descent_scan jmin jmax [nthreads] [extra_steps]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>
#include <stdint.h>

#define MAXJ 40
static int JMIN, JMAX, NTHREADS, EXTRA;

typedef unsigned long long u64;
typedef unsigned __int128 u128;

/* pow3[k] = 3^k mod 2^64, k < MAXJ */
static u64 pow3[MAXJ + 2];

/* lift: given word bits in w (bit i = w[i]), length j -> r_w mod 2^j */
static inline u64 lift_realizer(u64 w, int j) {
    u64 n = 0, B = 0;
    int s = 0; /* odd count among processed transitions */
    for (int i = 0; i < j; i++) {
        int wi = (w >> i) & 1;
        /* p3 = 3^s mod 2^(i+1) : use low (i+1) bits of pow3[s] */
        u64 p3 = pow3[s];
        if (i + 1 < 64) p3 &= ((1ULL << (i + 1)) - 1);
        u64 mod = (i + 1 < 64) ? ((1ULL << (i + 1)) - 1) : ~0ULL;
        u64 base = (p3 * n + B) & mod;
        if (((base >> i) & 1) != (u64)wi) n += (1ULL << i);
        if (wi) { B = 3 * B + (1ULL << i); s++; }
        B &= (j < 64) ? ((j == 64) ? ~0ULL : ((1ULL << j) - 1)) : ~0ULL;
    }
    return n & ((j < 64) ? ((1ULL << j) - 1) : ~0ULL);
}

/* simulate; returns first descent step i (1..steps) or 0 if none / hit 1 -> -1 */
static inline int orbit_descent(u64 n0, int steps) {
    u128 x = n0;
    for (int i = 1; i <= steps; i++) {
        if ((x & 1) == 0) x >>= 1;
        else x = (3 * x + 1) >> 1;
        if (x == 1) return -1;
        if (x < (u128)n0) return i;
    }
    return 0;
}

typedef struct {
    int j;
    u64 start, end; /* word-space slice [start,end) over bitmasks with bit0=1 */
    u64 total, desc_early, surv, hit1, min_descent_step_sum;
    FILE *out;
} Job;

static void *worker(void *arg) {
    Job *jb = (Job *)arg;
    int j = jb->j, steps = j + EXTRA;
    u64 jmask = (j < 64) ? ((1ULL << j) - 1) : ~0ULL;
    jb->total = jb->end - jb->start;
    /* iterate word masks: bit0=1 fixed; bits 1..j-1 vary -> space size 2^(j-1) */
    u64 nwords = 1ULL << (j - 1);
    u64 per = nwords / NTHREADS + 1;
    u64 lo = jb->start * per, hi = jb->end * per;
    if (hi > nwords) hi = nwords;
    jb->total = hi - lo;
    u64 surv_count = 0, desc_count = 0, hit1_count = 0;
    u64 step_sum = 0;
    char fname[256];
    snprintf(fname, sizeof fname, "surv_j%d_t%d.txt", j, jb->start);
    FILE *sf = fopen(fname, "w");
    for (u64 idx = lo; idx < hi; idx++) {
        /* word bits: bit0=1, bits1..j-1 = idx bits */
        u64 w = 1ULL | (idx << 1);
        w &= jmask;
        u64 r = lift_realizer(w, j);
        if (r == 0) continue;
        int d = orbit_descent(r, steps);
        if (d == -1) { hit1_count++; continue; }
        if (d > 0) { desc_count++; step_sum += d; continue; }
        /* survivor: no descent within steps */
        surv_count++;
        if (sf) fprintf(sf, "%llx r=%llu\n", (unsigned long long)w, (unsigned long long)r);
    }
    if (sf) fclose(sf);
    jb->surv = surv_count; jb->desc_early = desc_count; jb->hit1 = hit1_count;
    jb->min_descent_step_sum = step_sum;
    return NULL;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s jmin jmax [nthreads] [extra]\n", argv[0]); return 1; }
    JMIN = atoi(argv[1]); JMAX = atoi(argv[2]);
    NTHREADS = argc > 3 ? atoi(argv[3]) : 8;
    EXTRA = argc > 4 ? atoi(argv[4]) : 10;
    pow3[0] = 1;
    for (int i = 1; i <= MAXJ + 1; i++) pow3[i] = pow3[i-1] * 3ULL;
    for (int j = JMIN; j <= JMAX; j++) {
        if (j > MAXJ) { fprintf(stderr, "j too large\n"); break; }
        pthread_t th[64]; Job jobs[64];
        if (NTHREADS > 64) NTHREADS = 64;
        for (int t = 0; t < NTHREADS; t++) {
            jobs[t].j = j; jobs[t].start = t; jobs[t].end = t + 1; jobs[t].out = NULL;
            pthread_create(&th[t], NULL, worker, &jobs[t]);
        }
        u64 tot=0, ds=0, sv=0, h1=0, ss=0;
        for (int t = 0; t < NTHREADS; t++) {
            pthread_join(th[t], NULL);
            tot += jobs[t].total; ds += jobs[t].desc_early;
            sv += jobs[t].surv; h1 += jobs[t].hit1; ss += jobs[t].min_descent_step_sum;
        }
        printf("j=%d words=%llu descend=%llu hit1=%llu SURVIVORS=%llu avg_desc_step=%.2f\n",
               j, (unsigned long long)tot, (unsigned long long)ds,
               (unsigned long long)h1, (unsigned long long)sv,
               ds ? (double)ss / ds : 0.0);
        fflush(stdout);
    }
    return 0;
}
