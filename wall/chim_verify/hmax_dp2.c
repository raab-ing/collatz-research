#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
// capped DP: count B-survivors with all heights <= cap. hmax(B)=min cap with count=N(B).
// heights only need <= cap ~ 2*sqrt(B)*1.5. Use cap array sized dynamically.
int main(int argc,char**argv){
    int B=argc>1?atoi(argv[1]):600;
    double gamma=log(2.0)/log(3.0);
    int CAP=80;
    // precompute e_t for t=1..B
    static int e[200005];
    for(int t=1;t<=B;t++)e[t]=(int)floor(gamma*t+1e-9)-(int)floor(gamma*(t-1)+1e-9);
    // total N(B) uncapped: heights can reach ~sqrt(B)*2; use CAP safe=200
    // do capped counts for cap in {10,15,20,...,60}; find where count saturates = N(B)
    // First compute N(B) with generous cap
    int caps[]={8,12,16,20,24,28,32,36,40,48,56,64,80,120,200};
    int nc=sizeof(caps)/sizeof(int);
    for(int ci=0;ci<nc;ci++){
        int cap=caps[ci];
        double *dp=calloc(cap+2,sizeof(double)),*nd=calloc(cap+2,sizeof(double));
        dp[0]=1;
        for(int t=1;t<=B;t++){
            memset(nd,0,(cap+2)*sizeof(double));
            for(int h=0;h<=cap;h++){double v=dp[h];if(v==0)continue;
                // b=0: hn=h-e ; b=1: hn=h+1-e
                int h0=h-e[t],h1=h+1-e[t];
                if(h0>=1&&h0<=cap)nd[h0]+=v;
                if(h1>=1&&h1<=cap)nd[h1]+=v;
            }
            double*tmp=dp;dp=nd;nd=tmp;
        }
        double tot=0;for(int h=1;h<=cap;h++)tot+=dp[h];
        printf("B=%d cap=%3d survivors=%.4e log2=%.2f\n",B,cap,tot,log2(tot));
        free(dp);free(nd);
    }
    return 0;
}
