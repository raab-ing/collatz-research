#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define MAXI 170
static int thr[MAXI+1];
int main(int argc,char**argv){
    long long N = argc>1? atoll(argv[1]) : 67000000LL;
    long double rho = log2l(2.0L)/log2l(3.0L);
    for(int i=1;i<=MAXI;i++) thr[i]=(int)floorl(i*rho)+1;
    static long long firsthit[MAXI+1];
    for(int i=0;i<=MAXI;i++) firsthit[i]=-1;
    for(long long n=3;n<=N;n++){
        __int128 v=n; int s=0,E=0,contracted=0;
        for(int i=1;i<=MAXI;i++){
            int bit=(int)(v&1);
            if(bit){v=(3*v+1)/2;s++;}else v/=2;
            if(s>=thr[i])E=i;else{contracted=1;break;}
        }
        if(!contracted)E=MAXI;
        for(int L=1;L<=E;L++)if(firsthit[L]<0)firsthit[L]=n;
    }
    for(int L=10;L<=MAXI;L++){
        if(firsthit[L]>0)printf("%d %lld %.4f\n",L,firsthit[L],log2((double)firsthit[L]));
    }
    return 0;
}
