// ensemble: distribution of noise at floor events vs generic events, growth in t
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static u128 T(u128 v){return (v&1)?(3*v+1)/2:v/2;}
static double gam=0.6309297535714574;
int main(int argc,char**argv){
    u64 B=strtoull(argv[1],0,10);
    int TMAX=atoi(argv[2]);
    // noise histogram at floor events by log2, and max noise-at-floor per time bucket
    int histf[40]={0}, histg[40]={0};
    long long nf=0,ng=0;
    double maxf_by_t[256]={0}; long long cntf_by_t[256]={0};
    double sumsq_f=0, maxf_all=0; u64 argmax=0; int argt=0;
    for(u64 m=3;m<B;m+=2){
        u128 v=m; int W=0; double n=0.0;
        for(int t=1;t<=TMAX;t++){
            int fl0=(int)(gam*(t-1)+1e-9);
            int E0=W-fl0;
            int p=(int)(v&1); W+=p; v=T(v);
            n = p ? (3*n+1)/2 : n/2;
            int fl=(int)(gam*t+1e-9);
            int E1=W-fl;
            double lg = n>0? log2(n): 0;
            int bin=(int)(lg+2); if(bin<0)bin=0; if(bin>39)bin=39;
            if(E0==1){
                histf[bin]++; nf++;
                sumsq_f+=lg*lg;
                if(lg>maxf_all){maxf_all=lg;argmax=m;argt=t;}
                if(t<256){if(lg>maxf_by_t[t])maxf_by_t[t]=lg; cntf_by_t[t]++;}
            } else { histg[bin]++; ng++; }
            if(E1<1)break;
        }
    }
    printf("noise-at-floor log2 histogram (%lld events):\n",nf);
    for(int b=0;b<40;b++) if(histf[b])printf("  [%3d,%3d): %d (%.2f%%)\n",b-2,b-1,histf[b],100.0*histf[b]/nf);
    printf("noise-at-generic histogram (%lld events, compressed):\n",ng);
    for(int b=0;b<40;b++) if(histg[b])printf("  [%3d,%3d): %d\n",b-2,b-1,histg[b]);
    printf("MAX noise-at-floor overall: %.2f bits (seed %llu t=%d)\n",maxf_all,(unsigned long long)argmax,argt);
    printf("max noise-at-floor by time:\n");
    for(int t=10;t<=TMAX;t+=20) if(cntf_by_t[t])printf("  t=%3d maxlg=%.2f (n=%lld)\n",t,maxf_by_t[t],cntf_by_t[t]);
    return 0;
}
