#include <cstdint>
#include <iostream>
#include <iomanip>
#include <vector>
#include <omp.h>
using u64=std::uint64_t;using u128=unsigned __int128;
static constexpr int FRAC=63;
static constexpr u64 SCALE64=u64(1)<<FRAC;
static constexpr u128 SCALE=u128(SCALE64);
static const u64 ALPHA256[4]={
 0x7be5904d25fa41f7ULL,
 0x24f3e6a3a259b040ULL,
 0xa00b120a068badd1ULL,
 0x95c01a39fbd6879fULL
};
#include "cst_roof_interval_constants.inc"
struct Interval{u64 lo,hi;};
static inline void mul_small_mod256(u64 out[4],u64 d){
 u128 carry=0;
 for(int i=0;i<4;++i){
  u128 z=(u128)ALPHA256[i]*d+carry;
  out[i]=(u64)z;carry=(u64)(z>>64);
 }
}
static inline void complement256(const u64 r[4],u64 c[4]){
 u64 carry=1;
 for(int i=0;i<4;++i){
  u64 z=(u64)~r[i]+carry;
  c[i]=z;
  carry=(carry&&z==0)?1:0;
 }
}
static inline Interval mul_interval(Interval a,Interval b){
 // Positive fixed63 values <=1.  Lower uses round-down; upper uses round-up.
 u128 pl=(u128)a.lo*b.lo;
 u128 pu=(u128)a.hi*b.hi;
 u64 lo=(u64)(pl>>FRAC);
 u64 hi=(u64)((pu>>FRAC)+(((pu&(SCALE-1))!=0)?1:0));
 return{lo,hi};
}
static inline Interval pow2neg_interval(u64 xlo,u64 xhi){
 // Return a conservative interval for 2^-x over x in [xlo,xhi]/2^63.
 // Since the function decreases, use xhi for the lower branch and xlo for upper.
 Interval lower{SCALE64,SCALE64},upper{SCALE64,SCALE64};
 for(int bit=0;bit<63;++bit){
  int s=63-bit;
  if((xhi>>bit)&1ULL){
   Interval c{POW2NEG_LO[s],POW2NEG_HI[s]};
   lower=mul_interval(lower,c);
  }
  if((xlo>>bit)&1ULL){
   Interval c{POW2NEG_LO[s],POW2NEG_HI[s]};
   upper=mul_interval(upper,c);
  }
 }
 return{lower.lo,upper.hi};
}
static inline void fraction_interval63(const u64 r[4],u64 &lo,u64 &hi){
 // r/2^256.  The top limb is floor(r/2^192), a fixed64 fraction.  Shift to
 // fixed63 and pad by two ulps, far above fixed-point alpha error <1e-70.
 u64 x=r[3]>>1;
 lo=x>=2?x-2:0;
 hi=x+2;
 if(hi>=SCALE64)hi=SCALE64-1;
}
static inline u64 div_ceil_u128(u128 a,u64 b){
 u128 q=a/b,r=a%b;
 u128 qq=q+(r?1:0);
 u64 maxu=~u64(0);
 return qq>(u128)maxu?maxu:(u64)qq;
}
static inline u64 roof_upper_at(u128 memhi, const u64 rc[4]){
 // Conservative upper ceiling of mem/delta.  memhi is a fixed63 upper sum;
 // the gap exponent is evaluated by the same rigorous bit-factor interval.
 u64 glo,ghi;fraction_interval63(rc,glo,ghi);
 Interval u=pow2neg_interval(glo,ghi); // interval for 2^-gap
 // delta=(1-u)/u is decreasing in u, so u.hi gives the lower branch.
 u64 uhi=u.hi;
 if(uhi>=SCALE64) return ~u64(0); // gap too close to zero for this fixed scale
 u64 num=SCALE64-uhi;
 u128 scaled=(u128)num<<FRAC;
 u64 delta_lo=(u64)(scaled/uhi); // round down
 if(delta_lo==0)return ~u64(0);
 return div_ceil_u128(memhi,delta_lo);
}
int main(int argc,char**argv){
 long long start=argc>1?std::stoll(argv[1]):2000001;
 long long stop=argc>2?std::stoll(argv[2]):10781273;
 u64 radius=argc>3?std::stoull(argv[3]):710220447738ULL;
 int block=argc>4?std::stoi(argv[4]):4096;
 // Compute upper term intervals in parallel.  term[j] belongs to rotation index j.
 std::vector<u64> termhi(stop+1,0);std::vector<u128> blocksum(stop/block+2,0);
 #pragma omp parallel for schedule(static)
 for(long long j=0;j<stop;++j){
  u64 r[4];mul_small_mod256(r,(u64)j);
  u64 flo,fhi;fraction_interval63(r,flo,fhi);
  Interval z=pow2neg_interval(flo,fhi);
  // The rotation term is 2^-frac/3.  Ceil division keeps it an upper fixed63 value.
  u64 th=(u64)(((u128)z.hi+2)/3);
  termhi[j]=th;
 }
 // Accumulate whole blocks independently.  This pass is race-free: each
 // blocksum entry is written by exactly one iteration.  blocksum[b+1] is
 // the sum of block b, so the prefix value entering scan block bi is
 // blocksum[bi].
 #pragma omp parallel for schedule(static)
 for(long long b=0;b<(stop+block-1)/block;++b){
  long long j0=b*block,j1=std::min<long long>(stop,j0+block);
  u128 sum=0;
  for(long long j=j0;j<j1;++j)sum+=termhi[j];
  blocksum[b+1]=sum;
 }
 for(size_t i=1;i<blocksum.size();++i)blocksum[i]+=blocksum[i-1];
 u64 bestupper=0,bestval=0;long long bestd=0,first=0;
 #pragma omp parallel for schedule(static)
 for(long long bi=0;bi<(stop+block-1)/block;++bi){
  long long j0=bi*block,j1=std::min<long long>(stop,j0+block);
  u128 mem=blocksum[bi];
  u64 localbestupper=0,localbest=0;long long locald=0,localfirst=0;
  for(long long j=j0;j<j1;++j){
   mem+=termhi[j];
   long long d=j+1;
   if(d<start)continue;
   u64 rr[4],cc[4];mul_small_mod256(rr,(u64)d);complement256(rr,cc);
   u64 up=roof_upper_at(mem,cc);
   if(up==0)continue;
   if(stop<=200){
    #pragma omp critical
    std::cout<<"VAL "<<d<<" "<<up<<"\n";
   }
   if(up>=radius && !localfirst)localfirst=d;
   if(up>localbestupper){localbestupper=up;locald=d;}
  }
  #pragma omp critical
  {
   if(localbestupper>bestupper){bestupper=localbestupper;bestd=locald;}
   if(localfirst&&(!first||localfirst<first))first=localfirst;
  }
 }
 std::cout<<"{\"start\":"<<start<<",\"stop\":"<<stop<<",\"radius\":"<<radius
  <<",\"first_upper_crossing\":"<<first<<",\"tail_best_upper_integer\":"<<bestupper
  <<",\"tail_best_weight\":"<<bestd<<",\"radius_margin\":"<<(long long)radius-(long long)bestupper
  <<",\"block\":"<<block<<"}\n";
}
