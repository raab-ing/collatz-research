#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long double ld;
int main(){
    int N=15,Hmax=60;
    double g=log(2.0)/log(3.0);
    ld *dp=calloc(Hmax+2,sizeof(ld)),*nd=calloc(Hmax+2,sizeof(ld));
    dp[0]=1; int fl_prev=0;
    for(int t=1;t<=N;t++){
        int fl=(int)floor(g*t+1e-9); int e=fl-fl_prev; fl_prev=fl;
        for(int E=0;E<=Hmax;E++) nd[E]=0;
        for(int E=0;E<=Hmax;E++){ld v=dp[E];if(!v)continue;
            for(int b=0;b<=1;b++){int E2=E+b-e; if(E2<1||E2>Hmax)continue; nd[E2]+=v;}}
        ld tot=0; for(int E=0;E<=Hmax;E++){dp[E]=nd[E];tot+=dp[E];}
        printf("t=%d e=%d tot=%.3Le\n",t,e,tot);
    }
    return 0;
}
