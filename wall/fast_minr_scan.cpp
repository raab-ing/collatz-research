// Fast champion/min_r scanner.
// positive(seed) = # non-crossing coefficient steps = first t with
// 3^{W_t} < 2^t  <=>  W_t < t*gamma (gamma = log_3 2 = ln2/ln3).
// Parities via n_t mod 2^{shrinking modulus}; crossing via long-double thr.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <omp.h>

#define MAXL 20                 // 1280 bits; cap<=1200
static int CAP, NLIMB;          // NLIMB = limbs actually needed
static long double thr[4096];  // thr[t]=t*gamma

typedef struct { uint64_t a[MAXL]; } Num;

static inline int n_bit0(const Num*x){ return (int)(x->a[0]&1ULL); }
static inline void n_shr1(Num*x){
  for(int i=0;i<NLIMB-1;++i) x->a[i]=(x->a[i]>>1)|(x->a[i+1]<<63);
  x->a[NLIMB-1]>>=1;
}
static inline void mask_bits(Num*x,int keep){
  int limb=keep>>6, off=keep&63;
  for(int i=limb+1;i<NLIMB;++i) x->a[i]=0;
  if(off) x->a[limb]&=(1ULL<<off)-1;
  else if(limb<NLIMB) x->a[limb]=0;
}
// v = (3v+1)>>1 then mask to 'keep' bits ; uses NLIMB limbs
static inline void n_half3xp1(Num*x,int keep){
  uint64_t t[MAXL]; uint64_t c=1;
  for(int i=0;i<NLIMB;++i){
    __uint128_t cur=(__uint128_t)x->a[i]*3ULL + c;
    t[i]=(uint64_t)cur; c=(uint64_t)(cur>>64);
  }
  for(int i=0;i<NLIMB-1;++i) x->a[i]=(t[i]>>1)|(t[i+1]<<63);
  x->a[NLIMB-1]=t[NLIMB-1]>>1;
  mask_bits(x,keep);
}

int main(int argc,char**argv){
  if(argc<3){fprintf(stderr,"usage: bound cap\n");return 2;}
  long long bound=atoll(argv[1]); CAP=atoi(argv[2]);
  NLIMB=(CAP+66)/64+1; if(NLIMB>MAXL)NLIMB=MAXL;
  long double gamma=logl(2.0L)/logl(3.0L);
  for(int t=1;t<4096;++t) thr[t]=(long double)t*gamma;
  int nt=omp_get_max_threads();
  long long *gmin=(long long*)malloc(sizeof(long long)*(CAP+1));
  long long *gcnt=(long long*)malloc(sizeof(long long)*(CAP+1));
  for(int L=0;L<=CAP;++L){gmin[L]=bound;gcnt[L]=0;}
  long long **tmin=(long long**)malloc(sizeof(long long*)*nt),**tcnt=(long long**)malloc(sizeof(long long*)*nt);
  for(int i=0;i<nt;++i){tmin[i]=(long long*)malloc(sizeof(long long)*(CAP+1));tcnt[i]=(long long*)malloc(sizeof(long long)*(CAP+1));
    for(int L=0;L<=CAP;++L){tmin[i][L]=bound;tcnt[i][L]=0;}}

  #pragma omp parallel for schedule(static)
  for(long long seed=1;seed<bound;seed+=2){
    int id=omp_get_thread_num();
    Num v; memset(&v,0,sizeof(v)); v.a[0]=(uint64_t)seed; v.a[1]=0;
    int bits=CAP+2;
    int weight=0, positive=CAP;
    for(int t=1;t<=CAP;++t){
      int bit=n_bit0(&v); weight+=bit;
      if((long double)weight < thr[t]){ positive=t-1; break; }
      bits--;
      if(bit==0){ n_shr1(&v); mask_bits(&v,bits); }
      else n_half3xp1(&v,bits);
    }
    for(int L=1;L<=positive;++L){
      if(seed<tmin[id][L])tmin[id][L]=seed;
      tcnt[id][L]++;
    }
  }
  for(int L=1;L<=CAP;++L)for(int i=0;i<nt;++i){ if(tmin[i][L]<gmin[L])gmin[L]=tmin[i][L]; gcnt[L]+=tcnt[i][L]; }
  printf("{\"seed_bound\":%lld,\"cap\":%d,\"transitions\":[",bound,CAP);
  int first=1; long long last=-1;
  for(int L=1;L<=CAP;++L){
    if(gmin[L]==bound)break;
    if(gmin[L]!=last){ if(!first)printf(","); first=0; printf("[%d,%lld,%lld]",L,gmin[L],gcnt[L]); last=gmin[L]; }
  }
  printf("],\"rows\":[");
  first=1;
  for(int L=1;L<=CAP;++L){
    if(gmin[L]==bound)break;
    if(!first)printf(","); first=0; printf("[%d,%lld,%lld]",L,gmin[L],gcnt[L]);
  }
  printf("]}\n");
  return 0;
}
