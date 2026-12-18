// CRACK TEST clean: enumerate cone; at each floor event compute noise;
// find noise-maximizing word; compute its realizer exactly; compare scaling
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static double gam=0.6309297535714574;
static int N;
static double gmax=-1; static u64 gword=0; static int gt=0;
static int opos[64], nodd_g, wbit[64];
// second track: realizers of ALL words with noise in top band, min realizer among them
static u64 minreal_highnoise=~0ULL; static double thresh;
static long long highcount=0;
static void dfs(int t,int W,double n,u64 bits){
    int fl=(int)(gam*t+1e-9);
    int E=W-fl;
    if(E==1 && t>=10){
        double lg=n>0?log2(n):0;
        if(lg>gmax){gmax=lg;gword=bits;gt=t;
            // save odd positions of this word for realizer calc
        }
        // count words with noise near max for realizer stats
        if(lg>=thresh && t==N-2){
            highcount++;
            // compute realizer mod 2^t for this word — need odd positions
            // reconstruct from bits
            u64 mod=(1ULL<<t)-1;
            // inverse of 3 mod 2^t
            u64 inv=1; for(int b=1;b<t;b++) inv=inv*(2-3*inv);
            // inv3pow[k] = inv^k
            u64 S=0; int k=0;
            for(int s=0;s<t;s++) if((bits>>s)&1){
                k++;
                // term = 2^s * inv^k mod 2^t
                u64 term=1ULL<<s;
                u64 ik=1; for(int j=0;j<k;j++) ik=(u64)((u128)ik*inv & mod);
                term=(u64)((u128)term*ik & mod);
                S=(S+term)&mod;
            }
            u64 r=((u64)0-S)&mod; if(r==0)r=1ULL<<t;
            if(r<minreal_highnoise)minreal_highnoise=r;
        }
    }
    if(t==N)return;
    for(int b=0;b<=1;b++){
        int W2=W+b,fl2=(int)(gam*(t+1)+1e-9);
        if(W2-fl2<1)continue;
        dfs(t+1,W2, b? (3*n+1)/2 : n/2, bits|((u64)b<<t));
    }
}
int main(int argc,char**argv){
    N=atoi(argv[1]); thresh=atof(argv[2]);
    dfs(0,0,0.0,0);
    printf("N=%d: max noise-at-floor=%.3f bits (noise %.1f) at t=%d\n",N,gmax,pow(2,gmax),gt);
    printf("words with noise-lg >= %.2f at t=%d: %lld, their MIN realizer = %llu (%.1f bits)\n",
        thresh,N-2,highcount,minreal_highnoise,minreal_highnoise>0?log2((double)minreal_highnoise):0);
    return 0;
}
