#include <stdio.h>
#include <math.h>
#include <string.h>
#include <stdlib.h>
typedef long double ld;
int main(){
    int M=12; double theta=log2(3.0),gamma=log(2.0)/log(3.0);
    static ld dp[2][64]; memset(dp,0,sizeof dp); dp[0][0]=1;
    for(int t=0;t<M;t++){
        memset(dp[1],0,sizeof dp[1]);
        for(int o=0;o<=t;o++){ ld c=dp[0][o]; if(c==0)continue;
            if(t==0){dp[1][1]+=c;continue;}
            dp[1][o]+=c;
            if(o>=1){ if((double)t<(double)o*theta-1e-12) dp[1][o+1]+=c; }
            else dp[1][o+1]+=c;
        }
        memcpy(dp[0],dp[1],sizeof dp[1]);
        ld tot=0; for(int o=0;o<=t+1;o++)tot+=dp[0][o];
        printf("t=%d tot=%Le : ",t+1,tot);
        for(int o=0;o<=t+1;o++) if(dp[0][o]>0) printf("o%d=%.0Lf ",o,(double)dp[0][o]);
        printf("\n");
    }
    ld f=0; for(int o=0;o<64;o++) if((double)o>(double)M*gamma+1e-12) f+=dp[0][o];
    printf("final o>%g: %.0Lf\n",M*gamma,(double)f);
    return 0;
}
