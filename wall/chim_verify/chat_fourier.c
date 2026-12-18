// Fourier decay of Chat over TAIL ensemble: all comps into parts>=2, sum<=T
// compute Chat mod 3^T for each tail, then |sum_t omega^{t*c}|^2 for all t
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
static u128 powmod(u128 b,u64 e,u128 m){u128 r=1%m;b%=m;while(e){if(e&1)r=(u128)((r*b)%m);b=(u128)((b*b)%m);e>>=1;}return r;}
static u128 invmod(u128 a,u128 m){__int128 t=0,nt=1,r=m,nr=a%m;while(nr){__int128 q=r/nr,tmp;tmp=t-q*nt;t=nt;nt=tmp;tmp=r-q*nr;r=nr;nr=tmp;}if(t<0)t+=m;return(u128)t;}
static int T; static u128 MOD;
static u128 T2[512],TI2[512],T3[128],P3[128];
static int comp[128]; static long long cnt;
static u128 *vals; static long long nv,cap;
// Chat mod 3^T for arbitrary comp (any sum<=T): series needs terms 3^{S_j}*Hhat mod 3^T
// Hhat(a;r,S) = (3^a-2^a)*inv(2^{r+1+a+S}) mod 3^T  -- valid since we only need mod 3^{T-S_j}
static void Chat_mod(u128*out){
    int k=0; while(comp[k]>=0)k++; // comp terminated by -1? use Kglob instead
}
static int KG;
static void Chat_series(u128*out){
    int k=KG;
    int Suf[130]; Suf[k]=0;
    for(int j=k-1;j>=0;j--)Suf[j]=Suf[j+1]+comp[j];
    int aL=comp[k-1];
    u128 v=(T3[aL]>=T2[aL]?T3[aL]-T2[aL]:MOD+T3[aL]-T2[aL]);
    v=v*TI2[1+aL]%MOD;
    for(int j=k-2;j>=0;j--){int aj=comp[j],rj=k-1-j,Sj=Suf[j+1];
        u128 num=(T3[aj]>=T2[aj]?T3[aj]-T2[aj]:MOD+T3[aj]-T2[aj]);
        u128 h=num*TI2[rj+1+aj+Sj]%MOD;
        v=(v+P3[Sj]*h)%MOD;}
    *out=v;
}
static void dfs(int pos,int rem){ // compositions of rem into parts>=2 appended at pos; rem can be 0 -> record
    // we build comp[0..KG-1] left to right = prepend order? series uses comp[k-1]=last -- any order works as long as consistent
    if(rem==0){ if(KG>=1){ u128 c; Chat_series(&c); vals[nv++]=c; cnt++; } return; }
    // choose next part a>=2, but must leave room: parts>=2, no upper bound on count
    for(int a=2;a<=rem;a++){ comp[pos]=a; KG=pos+1; dfs(pos+1,rem-a); }
}
int main(int argc,char**argv){
    T=atoi(argv[1]);
    MOD=1;for(int i=0;i<T;i++)MOD*=3;
    T2[0]=1;for(int i=1;i<512;i++)T2[i]=(u128)((T2[i-1]*2)%MOD);
    TI2[0]=1;for(int i=1;i<512;i++)TI2[i]=invmod(T2[i],MOD);
    T3[0]=1;for(int i=1;i<128;i++)T3[i]=(u128)((T3[i-1]*3)%MOD);
    P3[0]=1;for(int i=1;i<128;i++)P3[i]=(u128)((P3[i-1]*3)%MOD);
    cap=20000000; vals=malloc(sizeof(u128)*cap); nv=0;cnt=0;
    // enumerate all compositions of every sum<=T into parts>=2
    // do it per exact sum s=2..T: compositions of s
    for(int s=2;s<=T;s++){
        // reset: enumerate comps of s
        // iterative DFS with explicit stack to allow variable length
        // reuse dfs with rem=s but it records only at rem==0 -- good, but pos continues
        // need comp array reset per s -- dfs writes comp[pos] fresh each call, KG set
        dfs(0,s);
        if(nv>=cap-1000000){fprintf(stderr,"cap!\n");break;}
    }
    printf("T=%d tails=%lld (3^T=%llu)\n",T,cnt,(unsigned long long)MOD);
    // Fourier: for each t in 1..MOD/2 compute |sum omega^{t c}| -- O(nv*MOD) too big for T>=12
    // instead: histogram then FFT? MOD=3^T not power of 2 -- do direct for small T only
    // print smallest residues + a few Fourier probes via Goertzel-like accumulation mod small primes? 
    // Simplest: output vals to file for python analysis
    FILE*f=fopen("fourier_vals.txt","w");
    for(long long i=0;i<nv;i++){char b[64];int p=63;b[p]=0;u128 x=vals[i];if(!x)b[--p]='0';while(x){b[--p]='0'+x%10;x/=10;}fprintf(f,"%s\n",b+p);}
    fclose(f);
    return 0;
}
