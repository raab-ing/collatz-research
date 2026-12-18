#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define MAXI 150
static int thr[MAXI+1];
int main(int argc,char**argv){
    long long N = argc>1? atoll(argv[1]) : 100000000LL;
    long double rho = log2l(2.0L)/log2l(3.0L); // = log_3 2
    for(int i=1;i<=MAXI;i++) thr[i]=(int)floorl(i*rho)+1;
    static long long firsthit[MAXI+1];
    for(int i=0;i<=MAXI;i++) firsthit[i]=-1;
    long long maxE=0,argmax=0;
    for(long long n=3;n<=N;n++){
        __int128 v=n; int s=0,E=0,contracted=0;
        for(int i=1;i<=MAXI;i++){
            int bit=(int)(v&1);
            if(bit){v=(3*v+1)/2;s++;}else v/=2;
            if(s>=thr[i])E=i;else{contracted=1;break;}
        }
        if(!contracted)E=MAXI;
        if(E>maxE){maxE=E;argmax=n;}
        for(int L=1;L<=E;L++)if(firsthit[L]<0)firsthit[L]=n;
        if(n%50000000==0)fprintf(stderr,"n=%lld maxE=%lld@%lld\n",n,maxE,argmax);
    }
    printf("N=%lld maxE=%lld at n=%lld log2n=%.2f ratio=%.3f\n",N,maxE,argmax,log2((double)argmax),(double)maxE/log2((double)argmax));
    printf(" L : min_n(E>=L) : log2(n)/L : E/log2n\n");
    for(int L=10;L<=MAXI;L+=5){
        if(firsthit[L]>0)printf("%3d : %12lld : %.4f : %.3f\n",L,firsthit[L],log2((double)firsthit[L])/L,(double)L/log2((double)firsthit[L]));
    }
    return 0;
}
