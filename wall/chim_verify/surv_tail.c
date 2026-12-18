#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef unsigned long long u64;
static u64 Tstep(u64 v){ return (v&1)?(3*v+1)/2:v/2; }
static int fl(int t){return (int)floor(log(2.0)/log(3.0)*t+1e-9);}
// For all odd x<2^B compute tau_PSC(x); histogram S(m)=#{x:tau>=m}
// B=26 -> 33.5M candidates, fast with early exit
int main(int argc,char**argv){
    int B=argc>1?atoi(argv[1]):26;
    int mmax=argc>2?atoi(argv[2]):700;
    double gamma=log(2.0)/log(3.0);
    static long long S[4096]; memset(S,0,sizeof S);
    u64 lim=1ULL<<B; long long tot=0;
    for(u64 x=1;x<lim;x+=2){
        u64 v=x;int o=0,tau=0;
        for(int t=1;t<=mmax;t++){
            int bit=v&1;o+=bit;
            if(o<fl(t)+1)break;
            tau=t; v=Tstep(v);
        }
        tot++;
        for(int m=1;m<=tau && m<4096;m++)S[m]++;
    }
    printf("B=%d candidates=%lld\n",B,tot);
    // print S(m) at selected m + fit log2(S) vs m and vs sqrt(m)
    for(int m=50;m<=mmax;m+=25){
        if(S[m]>0)printf("m=%d S=%lld log2S=%.2f log2S/m=%.4f log2S/sqrtm=%.4f\n",m,S[m],log2((double)S[m]),log2((double)S[m])/m,log2((double)S[m])/sqrt((double)m));
        else {printf("m=%d S=0\n",m);break;}
    }
    return 0;
}
