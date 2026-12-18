// verify: delta_j = alpha*(X_s - (1-{t gamma})) where X_s = W_s - s*gamma
// i.e. noise-at-floor = C * sum_{s odd} 2^{-alpha X_s} — exponential height functional
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static u128 T(u128 v){return (v&1)?(3*v+1)/2:v/2;}
static double gam=0.6309297535714574;
static double alp=1.584962500721156;
int main(int argc,char**argv){
    u64 m=strtoull(argv[1],0,10);
    int target=atoi(argv[2]);
    u128 v=m; int W=0;
    int opos[2048], Wall[2048];
    for(int t=1;t<=target;t++){
        int p=(int)(v&1);
        if(p){opos[W+1]=t-1;}
        Wall[t]=W+p;
        W+=p; v=T(v);
    }
    int t=target;
    double frac = t*gam - floor(t*gam);
    double c = 1.0 - frac;
    printf("t=%d: checking delta_j = alpha*(X_s - (1-{t gamma})), phase c=%.3f\n",t,c);
    for(int k=Wall[t];k>=Wall[t]-8;k--){
        int j=Wall[t]-k;
        int s=opos[k];
        int d=t-s;
        double delta = d - alp*j;
        // X at position s: use W at step s+1 counting odd at s (s is odd position)
        double Xs = Wall[s+1] - (s+1)*gam; // count after processing step s+1 hmm
        double pred = alp*(Xs - c);
        printf("  j=%d s=%d delta=%+.3f pred(alpha(X-c))=%+.3f diff=%+.3f\n",j,s,delta,pred,delta-pred);
    }
    return 0;
}
