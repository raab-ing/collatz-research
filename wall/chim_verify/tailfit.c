// measure exact noise-at-floor tail P(n_t > z) over cone length N
// fit: exponential in z (e^{-cz}) vs doubly-exponential / stretched
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static int N;
// histogram of noise-at-floor in linear bins z: [0,1),[1,2),...,[16,32)
static long long histbin[24]={0}; static long long tot=0;
static void dfs(int t,int W,double n){
    if(t==N)return;
    int fl=(int)(gam*t+1e-9);
    int X=W-fl;
    if(X==1&&t>=8){
        tot++;
        // linear bins of width 1 in noise units, capped
        int bin=(int)floor(n);
        if(bin>23)bin=23;
        histbin[bin]++;
    }
    for(int b=0;b<=1;b++){
        int W2=W+b,fl2=(int)(gam*(t+1)+1e-9);
        if(W2-fl2<1)continue;
        dfs(t+1,W2, b?(3*n+1)/2:n/2);
    }
}
int main(int argc,char**argv){
    N=atoi(argv[1]);
    dfs(0,0,0.0);
    printf("N=%d floor events(t>=8)=%lld\n",N,tot);
    printf("noise range   count    frac      log2(1/frac)\n");
    for(int i=0;i<12;i++){
        if(histbin[i]==0)continue;
        double fr=(double)histbin[i]/tot;
        printf(" [%2d,%2d)   %8lld  %.2e   %6.2f\n",i,i+1,histbin[i],fr,log2(1/fr));
    }
    // exponential-in-z test: log2(1/frac) linear in z <=> P ~ z^{-c/ln2} polynomial
    // doubly-exponential-in-bits: log2(1/frac) ~ c*2^z / ln2 etc.
    // print cumulative tail for the fit
    printf("\ncumulative tail P(n>z) at integer z:\n");
    long long cum=0;
    for(int i=11;i>=0;i--){
        cum+=histbin[i];
        if(cum>0 && i<=8){
            double fr=(double)cum/tot;
            printf(" z=%d  P=%.3e  log2(1/P)=%.2f\n",i,fr,log2(1/fr));
        }
    }
    return 0;
}
