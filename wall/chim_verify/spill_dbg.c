#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef unsigned long long u64;
static u64 Tstep(u64 v){ return (v&1)?(3*v+1)/2:v/2; }
static double gamma; static int fl[8192];
#define EHI 80
static double dp[EHI+1][1<<14], ndp[EHI+1][1<<14];
int main(){
    int B=16,m=40,Bp=12;
    gamma=log(2.0)/log(3.0);
    for(int t=0;t<8192;t++) fl[t]=(int)floor(gamma*t+1e-9);
    // check survivor RB and HB
    u64 x=27; int o=0; u64 v=x;
    for(int i=0;i<B;i++){o+=v&1;v=Tstep(v);} int HB=o-fl[B];
    printf("x=27 HB=%d fl[B]=%d\n",HB,fl[B]);
    // backward g table
    static double g[8192][EHI+1];
    for(int H=1;H<=EHI;H++) g[m][H]=1.0;
    for(int q=m-1;q>=B+Bp;q--){
        int de=fl[q+1]-fl[q];
        for(int H=1;H<=EHI;H++){double tot=0;for(int b=0;b<=1;b++){int H2=H+b-de;if(H2>=1&&H2<=EHI)tot+=g[q+1][H2];}g[q][H]=tot;}
    }
    printf("g[B+Bp][HB=%d]=%.6e  g[m-1][1]=%.6e\n",HB,g[B+Bp][HB],g[m-1][1]);
    // forward DP, print mass per step
    memset(dp,0,sizeof dp); dp[HB][0]=1.0;
    int vmod=1<<Bp;
    for(int u=0;u<Bp;u++){
        int q=B+u; int de=fl[q+1]-fl[q];
        memset(ndp,0,sizeof ndp);
        double mass=0;
        for(int H=1;H<=EHI;H++)for(int W=0;W<vmod;W++){
            double val=dp[H][W]; if(val==0)continue;
            mass+=val;
            for(int b=0;b<=1;b++){int H2=H+b-de;if(H2<1||H2>EHI)continue;int W2=(W+(((b)&1)<<u))&(vmod-1);ndp[H2][W2]+=val;}
        }
        memcpy(dp,ndp,sizeof dp);
        printf("u=%d q=%d de=%d mass_before=%.4e\n",u,q,de,mass);
    }
    double tot=0; for(int H=1;H<=EHI;H++)for(int W=0;W<vmod;W++)tot+=dp[H][W]*g[B+Bp][H];
    printf("tot_all=%.6e\n",tot);
    return 0;
}
