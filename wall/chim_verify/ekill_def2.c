#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
// Measure lambda_{B,D} in WINDOWS to see s-dependence of defect penalty.
#define ELO 0
#define EHI 400
static double dp[EHI-ELO+1], ndp[EHI-ELO+1];
int main(int argc,char**argv){
    int smax = argc>1?atoi(argv[1]):6000;
    double gamma = log(2.0)/log(3.0);
    // windows: [smax/4,smax/2], [smax/2,3smax/4], [3smax/4,smax]
    int W=4; int marks[W+1]; for(int i=0;i<=W;i++)marks[i]=smax*i/W;
    int Bs[]={0,1,2,3,5,8,13,21,34,55,89,144,233,377};
    int nB=sizeof(Bs)/sizeof(int);
    for(int bi=0;bi<nB;bi++){
        int B=Bs[bi];
        for(int D=0;D<=12;D+=3){
            memset(dp,0,sizeof(dp)); dp[D-ELO]=1.0;
            double lg[8]={0}; double run=0; int mi=0;
            for(int u=1;u<=smax;u++){
                int e=(int)floor(gamma*(B+u)+1e-9)-(int)floor(gamma*(B+u-1)+1e-9);
                memset(ndp,0,sizeof(ndp));
                for(int H=ELO;H<=EHI;H++){double v=dp[H-ELO];if(!v)continue;
                    for(int b=0;b<=1;b++){int H2=H+b-e; if(H2>=1&&H2<=EHI)ndp[H2-ELO]+=v;}}
                double S=0;for(int H=1;H<=EHI;H++)S+=ndp[H-ELO];
                if(S==0){printf("B=%d D=%d died\n",B,D);goto nx;}
                run+=log(S); for(int H=1;H<=EHI;H++)ndp[H-ELO]/=S;
                memcpy(dp,ndp,sizeof(dp));
                while(mi<W && u==marks[mi+1]){lg[mi]=run;mi++;}
            }
            printf("B=%3d D=%2d:",B,D);
            for(int i=0;i<W;i++){double lam=(lg[i+1]-lg[i])/(marks[i+1]-marks[i]);printf(" w%d=%.5f",i,lam/log(2.0));}
            printf("\n");fflush(stdout);
            nx:;
        }
    }
    return 0;
}
