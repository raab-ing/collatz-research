// N(m) with log-rescaling: track log2(count) via periodic normalization
#include <stdio.h>
#include <math.h>
#include <string.h>
#include <stdlib.h>
typedef double db;
#define MAXO 16384
static db dp[2][MAXO];
static double logscale=0;
int main(int argc,char**argv){
    int M=argc>1?atoi(argv[1]):1000;
    double theta=log2(3.0),gamma=log(2.0)/log(3.0);
    memset(dp,0,sizeof dp); dp[0][0]=1;
    for(int t=0;t<M;t++){
        memset(dp[1],0,sizeof dp[1]);
        for(int o=0;o<=t && o<MAXO-1;o++){ db c=dp[0][o]; if(c==0)continue;
            if(t==0){dp[1][1]+=c;continue;}
            dp[1][o]+=c;
            if(o>=1){ if((double)t<(double)o*theta-1e-12) dp[1][o+1]+=c; }
            else dp[1][o+1]+=c;
        }
        memcpy(dp[0],dp[1],sizeof dp[1]);
        // rescale if needed
        db mx=0; for(int o=0;o<MAXO;o++) if(dp[0][o]>mx)mx=dp[0][o];
        if(mx>1e250){ db inv=1e-250; for(int o=0;o<MAXO;o++)dp[0][o]*=inv; logscale+=250*log2(10.0); }
    }
    db f=0; for(int o=0;o<MAXO;o++) if((double)o>(double)M*gamma+1e-12) f+=dp[0][o];
    printf("N(%d): log2N=%.4f log2/m=%.6f (rescale %.1f)\n",M,log2(f)+logscale,(log2(f)+logscale)/M,logscale);
    return 0;
}
