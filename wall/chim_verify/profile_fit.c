// Extract stationary letter-count profile phi(d), d=k-gamma*m, and beta
// Uses F[W][r] DP (one-shot to M), then for each m the pmf over k.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef long double ld;
int main(int argc,char**argv){
    int M = argc>1?atoi(argv[1]):3000;
    double theta=log2(3.0), gamma=log(2.0)/log(3.0);
    // F[W][r]: #PSC words weight exactly W with r letters
    // F[W][r] = [W<r*theta] * sum_{a>=1} F[W-a][r-1]  (prefix sums per r)
    ld *F = calloc((size_t)(M+1)*(M/3+64), sizeof(ld)); // r <= ~M*gamma+slack
    int RMAX = M/2+64;
    #define FID(w,r) ((size_t)(w)*RMAX+(r))
    F[FID(0,0)]=1.0L;
    // process W increasing; for each r maintain prefix sum over W of F[.,r-1]
    // simpler: for each W, for each r, sum over a: F[W-a][r-1] -> need column sums
    // Precompute per r-1 cumulative: do DP over r outer? W<r*theta couples.
    // Use: for r from 1.., for W: F[W][r]=[W<r*theta]*S[r-1][W-1] where S[r-1][x]=sum_{W'<=x}F[W'][r-1]
    ld *S = calloc((size_t)(M+1)*(M/2+64), sizeof(ld)); // S[r][W] prefix over W for letter count r
    #define SID(r,w) ((size_t)(r)*(M+1)+(w))
    for(int r=1;r<=RMAX;r++){
        // build S[r-1] prefix first (S[r-1][W]=sum_{W'<=W}F[W'][r-1])
        // but F[.][r-1] for all W must be final before use -> process r sequentially, W inner
        ld acc=0;
        for(int W=0;W<=M;W++){ acc+=F[FID(W,r-1)]; S[SID(r-1,W)]=acc; }
        for(int W=1;W<=M;W++){
            if((double)W < r*theta - 1e-12L){
                F[FID(W,r)] = S[SID(r-1,W-1)];
            }
        }
    }
    // For each m, letter-count pmf: p_m(k)=sum_W? No: N(m)=sum_r F[m][r]? 
    // Wait: F[W][r] counts words of weight EXACTLY W with r letters.
    // PSC-m words have weight m? Weight = total bits = m. But boundary W<r*theta
    // applies at letter boundaries <= m; last letter ends at m.
    // Hmm: does F[m][r] count PSC words of length m? The recurrence enforces
    // W<r*theta at each letter START... need care: condition is at boundary after r-1 letters?
    // Earlier kdist_all used this and matched N(m) - trust it: N(m)=sum_r F[m][r].
    // Output profile: for select m, print k, p(k), and d=k-gamma*m
    int ms[] = {500,1000,1500,2000,2500,3000};
    for(int ii=0;ii<6;ii++){
        int m=ms[ii];
        ld tot=0; for(int r=0;r<RMAX;r++) tot+=F[FID(m,r)];
        if(tot<=0) continue;
        // find peak
        int kp=0; ld best=0;
        for(int r=0;r<RMAX;r++){ ld p=F[FID(m,r)]/tot; if(p>best){best=p;kp=r;} }
        double dm = kp - gamma*m;
        printf("m=%d N~2^%.2f peakk=%d d=%.3f\n", m, log2((double)tot), kp, dm);
        // print profile around peak: d offset -6..+10
        for(int r=kp-8;r<=kp+14;r++){
            if(r<0||r>=RMAX) continue;
            double p=(double)(F[FID(m,r)]/tot);
            if(p>1e-9) printf("   d=%+.1f p=%.5f\n", r-gamma*m, p);
        }
    }
    return 0;
}
