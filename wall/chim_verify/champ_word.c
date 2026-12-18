#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static u64 Tstep(u64 v){ return (v&1)?(3*v+1)/2:v/2; }
static double gamma; static int fl[8192];
int main(int argc,char**argv){
    u64 x=strtoull(argv[1],0,10);
    int m=atoi(argv[2]);
    gamma=log(2.0)/log(3.0);
    for(int t=0;t<8192;t++) fl[t]=(int)floor(gamma*t+1e-9);
    // parity word + letter decomposition (runs of 0s between 1s = letters a_i = #zeros+1?)
    // letter = maximal block ending in 1: a_i = position of i-th 1 minus (i-1)-th 1
    u64 v=x; int o=0;
    int par[8192];
    for(int i=0;i<m;i++){par[i]=v&1;o+=par[i];v=Tstep(v);}
    // heights H_t = o_t - fl[t]
    printf("x=%llu m=%d ones=%d gamma*m=%.1f\n",(unsigned long long)x,m,o,gamma*m);
    // letter boundaries: positions of 1s
    int ones_pos[8192],no=0;
    for(int i=0;i<m;i++) if(par[i]) ones_pos[no++]=i;
    printf("letters=%d (gamma*m/theta=%.1f)\n",no,gamma*m/log(2.0)/log(3.0)*log(2.0)/log(3.0));
    // letter sizes = gaps between consecutive 1-positions
    int gap[8192],ng=0;
    int prev=-1;
    for(int i=0;i<no;i++){int g=ones_pos[i]-prev; gap[ng++]=g; prev=ones_pos[i];}
    // print first 60 gaps and H trajectory summary
    printf("first gaps:"); for(int i=0;i<ng&&i<60;i++)printf(" %d",gap[i]); printf("\n");
    // H_t min/max/mean
    int omin=1<<30,omax=-1; double os=0; int o2=0;
    for(int t=0;t<m;t++){o2+=par[t];int H=o2-fl[t+1]; if(H<omin)omin=H; if(H>omax)omax=H; os+=H;}
    printf("H_t: min=%d max=%d mean=%.2f end=%d\n",omin,omax,os/m,o2-fl[m]);
    // gap histogram
    int h[32]={0}; for(int i=0;i<ng;i++) if(gap[i]<32)h[gap[i]]++;
    printf("gap hist:"); for(int i=1;i<20;i++)printf(" %d:%d",i,h[i]); printf("\n");
    return 0;
}
