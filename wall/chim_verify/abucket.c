// For each n: compute parity word to depth L, decompose bubbles -> A,k,Lskel
// Track min n for each (Lbucket, Abucket). Prints per-L min and argmin-A.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
#define MAXL 256
#define NL 64
#define NA 64
static uint64_t best[NL][NA];
int main(int argc,char**argv){
    uint64_t N = argc>1?strtoull(argv[1],0,10):1000000000ULL;
    int nth = argc>2?atoi(argv[2]):56;
    for(int i=0;i<NL;i++)for(int j=0;j<NA;j++)best[i][j]=~0ULL;
    #pragma omp parallel for num_threads(nth) schedule(dynamic,1<<20)
    for(int64_t nn=1;nn<(int64_t)N;nn++){
        uint64_t n=(uint64_t)nn;
        unsigned __int128 x=n; uint64_t w[4]={0,0,0,0}; int L=0;
        long double marg=0; int s=0;
        const long double rho=0.6309297535714574L;
        int dead=0;
        while(L<MAXL && !dead){
            int b = (int)(x&1); w[L>>6] |= (uint64_t)b<<(L&63); L++;
            if(b){s++; marg += 1.0L-rho; x=(3*x+1)>>1;} else {marg += -rho; x>>=1;}
            if(x > (((unsigned __int128)1)<<120)){ L=MAXL; break; }
            if(marg < -1e-9L) dead=1;
        }
        int Le = dead? L-1 : L;
        if(Le<8) continue;
        int A=0,k=0,pos=0;
        while(pos+2<Le){
            int a=0; while(pos+a<Le && ((w[(pos+a)>>6]>>((pos+a)&63))&1)) a++;
            if(a<2) break;
            if(pos+a>=Le || ((w[(pos+a)>>6]>>((pos+a)&63))&1)) break;
            A+=a; k++; pos += a+1;
        }
        int lb = Le/4; if(lb>=NL)lb=NL-1;
        int ab = A/4; if(ab>=NA)ab=NA-1;
        #pragma omp critical
        { if(n<best[lb][ab]) best[lb][ab]=n; }
    }
    // per-L: min over A, and also min-n for A>=16 (extreme-A test)
    for(int lb=0;lb<NL;lb++){
        uint64_t mn=~0ULL; int am=-1;
        uint64_t mnhi=~0ULL;
        for(int ab=0;ab<NA;ab++){
            if(best[lb][ab]<mn){mn=best[lb][ab];am=ab;}
            if(ab>=4 && best[lb][ab]<mnhi) mnhi=best[lb][ab];
        }
        if(mn!=~0ULL) printf("L~%d min_n=%llu A~%d | min_n(A>=16)=%llu\n",
            lb*4+2,(unsigned long long)mn,am*4,(unsigned long long)mnhi);
    }
    return 0;
}
