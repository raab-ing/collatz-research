// Dump all seeds <= bound whose coefficient-survival positive >= L.
// Same mod-2^{shrinking} parity extraction as fast_minr_scan.
// Usage: bound L  -> prints "seed positive" per line to stdout.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <omp.h>
#define MAXL 20
static int CAP,NLIMB;
static long double thr[4096];
typedef struct{uint64_t a[MAXL];}Num;
static inline int n_bit0(const Num*x){return (int)(x->a[0]&1ULL);}
static inline void n_shr1(Num*x){for(int i=0;i<NLIMB-1;++i)x->a[i]=(x->a[i]>>1)|(x->a[i+1]<<63);x->a[NLIMB-1]>>=1;}
static inline void mask_bits(Num*x,int keep){int limb=keep>>6,off=keep&63;for(int i=limb+1;i<NLIMB;++i)x->a[i]=0;if(off)x->a[limb]&=(1ULL<<off)-1;else if(limb<NLIMB)x->a[limb]=0;}
static inline void n_half3xp1(Num*x,int keep){uint64_t t[MAXL];uint64_t c=1;for(int i=0;i<NLIMB;++i){__uint128_t cur=(__uint128_t)x->a[i]*3ULL+c;t[i]=(uint64_t)cur;c=(uint64_t)(cur>>64);}for(int i=0;i<NLIMB-1;++i)x->a[i]=(t[i]>>1)|(t[i+1]<<63);x->a[NLIMB-1]=t[NLIMB-1]>>1;mask_bits(x,keep);}
int main(int argc,char**argv){
  if(argc<3){fprintf(stderr,"usage: bound L\n");return 2;}
  long long bound=atoll(argv[1]); int L=atoi(argv[2]); CAP=L+2;
  NLIMB=(CAP+66)/64+1; if(NLIMB>MAXL)NLIMB=MAXL;
  long double gamma=logl(2.0L)/logl(3.0L);
  for(int t=1;t<4096;++t)thr[t]=(long double)t*gamma;
  // collect survivors per thread into buffers
  #pragma omp parallel
  {
    int id=omp_get_thread_num();
    char fn[256]; snprintf(fn,256,"surv_%d.txt",id);
    FILE*f=fopen(fn,"w");
    #pragma omp for schedule(static) nowait
    for(long long seed=1;seed<bound;seed+=2){
      Num v; memset(&v,0,sizeof(v)); v.a[0]=(uint64_t)seed; v.a[1]=0;
      int bits=CAP+2, weight=0, positive=CAP;
      for(int t=1;t<=CAP;++t){
        int bit=n_bit0(&v); weight+=bit;
        if((long double)weight<thr[t]){positive=t-1;break;}
        bits--;
        if(bit==0){n_shr1(&v);mask_bits(&v,bits);}else n_half3xp1(&v,bits);
      }
      if(positive>=L) fprintf(f,"%lld %d\n",seed,positive);
    }
    fclose(f);
  }
  return 0;
}
