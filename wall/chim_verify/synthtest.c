// THE SELECTION-FREE TEST: synthetic entropy-constrained ensembles.
// no death, no selection — pure sequence statistics. question: does an ensemble
// of sequences generated from only h bits of total entropy show compounding
// suppression of sustained density runs vs independent sequences?
//
// ENSEMBLE A (independent): 2^h sequences, each fully random (entropy huge)
// ENSEMBLE B (thin): sequences = overlapping windows of ONE random tape of
//   length h+T — total entropy h+T bits — extreme cross-correlation structure
// ENSEMBLE C (multiply): bits of (s * oddconst mod 2^T) — arithmetic bit structure
//   with h bits entropy — closest analog to Collatz seeds
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngstate=88172645463325252ULL;
static inline unsigned long long xr(){ rngstate^=rngstate<<13;rngstate^=rngstate>>7;rngstate^=rngstate<<17; return rngstate;}
#define T 180
int main(){
    int h=16;
    long long ns=1LL<<h;
    int W=15, thr=9;
    // build tape for ensemble B
    static unsigned char tape[65536+T+64];
    for(int i=0;i<65536+T+64;i++)tape[i]=xr()&1;
    // measure consecutive-run distributions at position 30 (arbitrary — no death)
    double cuma[8]={0},cumb[8]={0},cumc[8]={0};
    static double ra[8],rb[8],rc[8];
    for(long long s=0;s<ns;s++){
        unsigned char sa[T], sb[T], sc[T];
        // A: independent random
        for(int j=0;j<T;j++)sa[j]=xr()&1;
        // B: tape window at offset s
        for(int j=0;j<T;j++)sb[j]=tape[s+j];
        // C: bits of s*oddconst mod 2^T — arithmetic multiply structure
        unsigned long long v=(unsigned long long)(2*s+1)*0x9E3779B97F4A7C15ULL;
        // take T lowish bits unfolding — use bits 0..T-1 of the product evolution
        for(int j=0;j<T;j++){ sc[j]=(v>>j)&1; }
        int ga=0,gb=0,gc=0;
        for(int w=0;w<6;w++){
            int ca=0,cb=0,cc=0;
            for(int j=30+W*w;j<30+W*w+W;j++){ca+=sa[j];cb+=sb[j];cc+=sc[j];}
            if(ca>=thr)ga++; else break;
        }
        for(int w=0;w<6;w++){
            int cb=0,cc=0;
            for(int j=30+W*w;j<30+W*w+W;j++){cb+=sb[j];cc+=sc[j];}
            if(cb>=thr)gb++; else break;
        }
        for(int w=0;w<6;w++){
            int cc=0;
            for(int j=30+W*w;j<30+W*w+W;j++)cc+=sc[j];
            if(cc>=thr)gc++; else break;
        }
        ra[ga]++;rb[gb]++;rc[gc]++;
    }
    double ca=0,cb=0,cc=0;
    for(int k=7;k>=0;k--){ca+=ra[k];cb+=rb[k];cc+=rc[k];cuma[k]=ca/ns;cumb[k]=cb/ns;cumc[k]=cc/ns;}
    printf("run-length distributions, P(run>=k) of density>=0.6 windows, position 30:\n");
    printf(" k    A-indep    B-tape     C-mult     B/A      C/A   (ratios<1 = compounding cost)\n");
    for(int k=1;k<=6;k++){
        printf(" %d   %.4f     %.4f     %.4f     %.3f    %.3f\n",k,cuma[k],cumb[k],cumc[k],
            cuma[k]>0?cumb[k]/cuma[k]:0,cuma[k]>0?cumc[k]/cuma[k]:0);
    }
    // key analysis — C/A per-window decay structure
    printf("\nper-window extension factors (P(k+1|k)):\n");
    printf(" k    A       B       C\n");
    for(int k=1;k<6;k++){
        printf(" %d   %.4f   %.4f   %.4f\n",k,
            cuma[k]>0?cuma[k+1]/cuma[k]:0,
            cumb[k]>0?cumb[k+1]/cumb[k]:0,
            cumc[k]>0?cumc[k+1]/cumc[k]:0);
    }
    return 0;
}
