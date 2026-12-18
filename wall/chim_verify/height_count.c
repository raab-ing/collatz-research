// height_count.c — count cone-surviving parity words of length N whose
// meander height E_t = W_t - floor(t*gamma) stays in [1,Hcap].
// Prints count (via double) and exponent log2(count)/N per Hcap.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long double ld;
int main(int argc,char**argv){
    int N = atoi(argv[1]);
    int Hmax = argc>2? atoi(argv[2]) : N;
    double g = log(2.0)/log(3.0);
    ld *dp = calloc(Hmax+2,sizeof(ld)), *nd = calloc(Hmax+2,sizeof(ld));
    dp[0]=1; int fl_prev=0;
    for(int t=1;t<=N;t++){
        int fl=(int)floor(g*t+1e-9); int e=fl-fl_prev; fl_prev=fl;
        for(int E=0;E<=Hmax;E++) nd[E]=0;
        for(int E=0;E<=Hmax;E++){ld v=dp[E];if(v==0)continue;
            for(int b=0;b<=1;b++){int E2=E+b-e; if(E2<1||E2>Hmax)continue; nd[E2]+=v;}}
        for(int E=0;E<=Hmax;E++) dp[E]=nd[E];
    }
    ld tot=0; for(int E=1;E<=Hmax;E++) tot+=dp[E];
    double td=(double)tot;
    printf("N=%d Hcap=%d count=%.6e log2=%.2f exp=%.4f\n",
           N,Hmax,td, td>0?log2(td):-1.0, td>0?log2(td)/N:0.0);
    return 0;
}
