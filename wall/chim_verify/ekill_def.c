#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
// Normalized killed-chain DP: dp[H] scaled so sum=1 each step; accumulate log-growth.
// lambda = lim log N_s / s  (N_s = #surviving bit-strings length s)
#define ELO 0
#define EHI 400
static double dp[EHI-ELO+1], ndp[EHI-ELO+1];
int main(int argc,char**argv){
    int smax = argc>1?atoi(argv[1]):2000;
    double gamma = log(2.0)/log(3.0);
    int Bs[] = {0,1,2,3,5,8,13,21,34,55,89,144,233,377,610};
    int nB = sizeof(Bs)/sizeof(int);
    int mark1=smax*2/5, mark2=smax;
    for(int bi=0;bi<nB;bi++){
        int B=Bs[bi];
        for(int D=0;D<=10;D++){
            memset(dp,0,sizeof(dp)); dp[D-ELO]=1.0;
            double lg1=0,lg2=0, cap=0; // log-growth accumulators at marks
            double run=0; // running log growth
            for(int u=1;u<=smax;u++){
                int e = (int)floor(gamma*(B+u)+1e-9) - (int)floor(gamma*(B+u-1)+1e-9);
                memset(ndp,0,sizeof(ndp));
                for(int H=ELO;H<=EHI;H++){
                    double v=dp[H-ELO]; if(v==0) continue;
                    for(int b=0;b<=1;b++){
                        int H2 = H + b - e;
                        if(H2>=1){ if(H2<=EHI) ndp[H2-ELO]+=v; else cap+=v; }
                    }
                }
                double S=0; for(int H=1;H<=EHI;H++) S+=ndp[H-ELO];
                if(S==0){ printf("B=%d D=%d DIED u=%d\n",B,D,u); goto next; }
                run += log(S);
                for(int H=1;H<=EHI;H++) ndp[H-ELO]/=S;
                memcpy(dp,ndp,sizeof(dp));
                if(u==mark1) lg1=run;
                if(u==mark2) lg2=run;
            }
            {
                double lam = (lg2-lg1)/(mark2-mark1);
                printf("B=%3d D=%2d lambda=%.6f beta=%.6f cap=%.3g\n",B,D,lam,lam/log(2.0),cap);
                fflush(stdout);
            }
            next:;
        }
    }
    return 0;
}
