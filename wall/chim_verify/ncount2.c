#include <stdio.h>
#include <math.h>
#include <string.h>
#include <stdlib.h>
typedef double db;
#define MAXO 16384
static db dp[2][MAXO];
int main(int argc,char**argv){
    int M=argc>1?atoi(argv[1]):100;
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
        if(t%50==49){ db tot=0; for(int o=0;o<MAXO;o++)tot+=dp[0][o]; printf("t=%d tot=%.3e\n",t+1,tot);}
    }
    db f=0; for(int o=0;o<MAXO;o++) if((double)o>(double)M*gamma+1e-12) f+=dp[0][o];
    printf("N(%d)=%.6e log2/m=%.5f\n",M,f,log2(f)/M);
    return 0;
}
