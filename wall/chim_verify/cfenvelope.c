// does the noise envelope at floor time t track the Diophantine quality of t*gamma?
// for each floor time t: max noise vs {t gamma} proximity to 1 (i.e. 1-{t gamma})
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static int N;
static double maxn[64]={0};
static void dfs(int t,int W,double n){
    int fl=(int)(gam*t+1e-9);
    int E=W-fl;
    if(E==1){
        double lg=n>0?log2(n):0;
        if(lg>maxn[t])maxn[t]=lg;
    }
    if(t==N)return;
    for(int b=0;b<=1;b++){
        int W2=W+b,fl2=(int)(gam*(t+1)+1e-9);
        if(W2-fl2<1)continue;
        dfs(t+1,W2, b? (3*n+1)/2 : n/2);
    }
}
int main(int argc,char**argv){
    N=atoi(argv[1]);
    dfs(0,0,0.0);
    printf("t  max-noise-lg  1-{t*gamma}  pred-mean  excess\n");
    for(int t=8;t<N;t++) if(maxn[t]>0){
        double fr=t*gam-floor(t*gam);
        double c=1.0-fr;
        double predmean=1.585*c+1.0;
        printf("%2d   %5.2f        %5.3f      %5.2f    %+5.2f\n",t,maxn[t],c,predmean,maxn[t]-predmean);
    }
    return 0;
}
