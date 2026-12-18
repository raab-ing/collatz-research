// N(m) = #binary strings length m that are valid PSC words:
//  - bit0 = '1' (letters start with 1)
//  - every '1' at index t (with o ones before it, o>=1) completes letter o:
//    check W_o = t < o*theta   [theta = log2 3]
//  - final letter k completes at m: check m < k*theta  <=>  o_final > m*gamma
#include <stdio.h>
#include <math.h>
#include <string.h>
#include <stdlib.h>
typedef long double ld;
#define MAXM 4096
#define MAXO 4096
static ld dp[2][MAXO];
int main(int argc,char**argv){
    int M = argc>1?atoi(argv[1]):200;
    double theta=log2(3.0), gamma=log(2.0)/log(3.0);
    memset(dp,0,sizeof dp);
    dp[0][0]=1; // before any bits
    for(int t=0;t<M;t++){
        memset(dp[1],0,sizeof dp[1]);
        for(int o=0;o<=t;o++){
            ld c=dp[0][o]; if(c==0) continue;
            if(t==0){ dp[1][1]+=c; continue; } // first bit must be '1'
            dp[1][o]+=c; // append '0' (extends current letter)
            if(o>=1){ if((double)t < (double)o*theta - 1e-12) dp[1][o+1]+=c; }
            else dp[1][o+1]+=c;
        }
        memcpy(dp[0],dp[1],sizeof dp[1]);
    }
    // final filter: o > m*gamma  (last letter check m < o*theta)
    ld tot=0;
    for(int o=0;o<MAXO;o++) if((double)o > (double)M*gamma + 1e-12) tot+=dp[0][o];
    printf("N(%d) = %.6Le   log2/m = %.5Lf\n",M,tot,log2l(tot)/M);
    return 0;
}
