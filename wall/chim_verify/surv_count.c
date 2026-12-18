#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64;
static u64 T(u64 v){return (v&1)?(3*v+1)/2:v/2;}
static double gam=0.6309297535714574;
// survival: W_t >= floor(t*gam)+1 for all t<=N  <=>  coefficient rho_t>=1
static int survives(u64 m,int N){
    int W=0;
    for(int t=1;t<=N;t++){
        int p=m&1; W+=p; m=T(m);
        int fl=(int)(gam*t+1e-9);
        if(W<fl+1) return 0;
    }
    return 1;
}
int main(int argc,char**argv){
    int N=atoi(argv[1]); u64 B=strtoull(argv[2],0,10);
    long long cnt=0; u64 first=0;
    for(u64 m=1;m<=B;m++) if(survives(m,N)){cnt++; if(!first)first=m;}
    printf("N=%d B=%llu survivors=%lld first=%llu rate=%.3e\n",N,(unsigned long long)B,cnt,(unsigned long long)first,(double)cnt/B);
    return 0;
}
