// Letter-count distribution A(m,k) of PSC words + resonant slice k*(m)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64;
typedef long double ld;
static int m,K;
static ld theta;
// dp[W][r] = count; iterate W decreasing like ncount
static u64 dp[512][512];
int main(int argc,char**argv){
    m=argc>1?atoi(argv[1]):40;
    theta=log2l(3.0L);
    K=m+2;
    // count words by (W,r): same recurrence as ncount but keep full table
    static u64 C[512][512];
    memset(C,0,sizeof C);
    for(int r=0;r<=m;r++) C[m][r] = (r==0 || (ld)m < (ld)r*theta-1e-18L)?1:0;
    for(int W=m-1;W>=0;W--)for(int r=0;r<=m;r++){
        if(r>0 && (ld)W >= (ld)r*theta-1e-18L){C[W][r]=0;continue;}
        u64 tot=0;
        for(int a=1;a<=m-W;a++){int r2=r+1;u64 W2=W+a;
            if((ld)W2 >= (ld)r2*theta-1e-18L)break; tot+=C[W2][r2];}
        C[W][r]=tot;
    }
    u64 N=C[0][0];
    // letter-count distribution: need joint (W,r) is already letter count r!
    // A(m,k) = number of PSC-m words with exactly k letters = sum over paths ending r=k
    // C[0][0] sums all; per-k: rerun DP tracking end r? The recurrence C[W][r] counts
    // completions from state (W,r); words with total k letters = paths 0->m with k steps.
    // Do forward DP instead: F[W][r] = #words of weight W with r letters (PSC-so-far)
    static u64 F[512][512]; memset(F,0,sizeof F);
    F[0][0]=1;
    for(int W=1;W<=m;W++)for(int r=1;r<=m;r++){
        // last letter weight a = W - Wprev, Wprev = W-a; need Wprev < (r-1)*theta i.e. prev state valid
        // and new boundary W < r*theta (or W==m final: m<r*theta)
        u64 tot=0;
        for(int a=1;a<W;a++){int Wp=W-a; if(Wp<0)break;
            if(F[Wp][r-1]==0)continue;
            // prev state (Wp,r-1) must be valid: r-1==0 or Wp<(r-1)*theta
            if(r-1>0 && (ld)Wp >= (ld)(r-1)*theta-1e-18L) continue;
            // this letter ends at W: if W<m need W<r*theta; if W==m need m<r*theta
            if(W<m){ if((ld)W >= (ld)r*theta-1e-18L) continue; }
            else { if(!((ld)m < (ld)r*theta-1e-18L)) continue; }
            tot+=F[Wp][r-1];
        }
        // also a==W (first letter from Wp=0,r-1=0): Wp=0 -> a=W handled by a<W? a=W gives Wp=0
        // include a=W case: prev (0,0)
        {int Wp=0; if(F[0][r-1] && (r-1==0 || (ld)0<(ld)(r-1)*theta-1e-18L)){
            int ok = (W<m)? ((ld)W<(ld)r*theta-1e-18L) : ((ld)m<(ld)r*theta-1e-18L);
            if(ok) tot+=F[0][r-1];
        }}
        F[W][r]=tot;
    }
    // check total
    u64 tot=0; for(int r=0;r<=m;r++) tot+=F[m][r];
    printf("m=%d N=%llu (F-total=%llu)\n",m,N,tot);
    // print distribution
    double sum=0; for(int r=0;r<=m;r++) sum+=F[m][r];
    // resonant k*
    ld lo=(m-1)/theta, hi=m/theta; int kstar=-1;
    for(int k=(int)floor(lo)+1;k<=(int)ceil(hi);k++) if((ld)k>lo && (ld)k<=hi) kstar=k;
    printf("k*(m)=%d  interval (%.3f,%.3f]\n",kstar,(double)lo,(double)hi);
    for(int r=0;r<=m;r++) if(F[m][r]){
        double frac=F[m][r]/sum;
        printf("  k=%3d A=%llu frac=%.5f%s\n",r,F[m][r],frac,(r==kstar)?"  <-- k*":"");
    }
    return 0;
}
