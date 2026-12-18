// verify noise decomposition: n_t = sum_j 2^{-delta_j}, delta_j = d_j - 1.585j
// for the champion orbit words at floor times; inspect deviation structure
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static u128 T(u128 v){return (v&1)?(3*v+1)/2:v/2;}
static double gam=0.6309297535714574;
static double alp=1.584962500721156; // log2(3)
int main(int argc,char**argv){
    u64 m=strtoull(argv[1],0,10);
    u128 v=m; int W=0;
    int opos[2048]; double n=0.0;
    for(int t=1;t<600;t++){
        int fl0=(int)(gam*(t-1)+1e-9);
        int E0=W-fl0;
        int p=(int)(v&1);
        if(p)opos[W+1]=t-1; // position of the (W+1)-th odd (0-indexed time)
        W+=p; v=T(v);
        n = p ? (3*n+1)/2 : n/2;
        int fl=(int)(gam*t+1e-9);
        if(E0==1 && p==0){;} // dead zone
        if(E0==1){
            // reconstruct deviation sum: for odds at positions o_k (0-indexed),
            // noise contribution: examine last odds before time t
            // d_j for j-th from last odd; count odds AFTER position = j
            double sumdev=0; int jmax=W;
            printf(" t=%d floor: noise=%.3f bits lg=%.2f | deviations j, d_j, delta_j, 2^-delta:\n",
                t,n,log2(n));
            int shown=0;
            for(int k=W;k>=1 && shown<12;k--){
                int j=W-k; // odds strictly after position o_k up to time t (in window)
                int d=t-opos[k];
                double delta = d - alp*j;
                double term = pow(2,-delta);
                sumdev += term;
                printf("   j=%2d d=%3d delta=%+7.2f term=%8.4f\n",j,d,delta,term);
                shown++;
            }
            printf("   sum of shown terms=%.3f noise=%.3f\n",sumdev,n);
        }
        if(W-fl<1)break;
    }
    return 0;
}
