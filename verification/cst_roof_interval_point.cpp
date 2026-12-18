#include <cstdint>
#include <iostream>
#include <vector>
#include <string>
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
 u128 pl=(u128)a.lo*b.lo;
 u128 pu=(u128)a.hi*b.hi;
 u64 lo=(u64)(pl>>FRAC);
 u64 hi=(u64)((pu>>FRAC)+(((pu&(SCALE-1))!=0)?1:0));
 return{lo,hi};
}
static inline Interval pow2neg_interval(u64 xlo,u64 xhi){
 Interval lower{SCALE64,SCALE64},upper{SCALE64,SCALE64};
 for(int bit=0;bit<63;++bit){
  int s=63-bit;
  if((xhi>>bit)&1ULL)lower=mul_interval(lower,{POW2NEG_LO[s],POW2NEG_HI[s]});
  if((xlo>>bit)&1ULL)upper=mul_interval(upper,{POW2NEG_LO[s],POW2NEG_HI[s]});
 }
 return{lower.lo,upper.hi};
}
static inline void fraction_interval63(const u64 r[4],u64 &lo,u64 &hi){
 u64 x=r[3]>>1;
 lo=x>=2?x-2:0;
 hi=x+2;
 if(hi>=SCALE64)hi=SCALE64-1;
}
static std::string str_u128(u128 x){
 if(!x)return"0";
 std::string s;
 while(x){int digit=x%10;s.insert(s.begin(),char('0'+digit));x/=10;}
 return s;
}
int main(int argc,char**argv){
 long long weight=argc>1?std::stoll(argv[1]):10781274;
 u64 radius=argc>2?std::stoull(argv[2]):710220447738ULL;
 int nt=omp_get_max_threads();
 std::vector<u128> partlo(nt,0),parthi(nt,0);
 #pragma omp parallel
 {
  int tid=omp_get_thread_num();
  u128 lo=0,hi=0;
  #pragma omp for schedule(static)
  for(long long j=0;j<weight;++j){
   u64 r[4];mul_small_mod256(r,(u64)j);
   u64 flo,fhi;fraction_interval63(r,flo,fhi);
   Interval z=pow2neg_interval(flo,fhi);
   lo+=z.lo/3;
   hi+=(u64)(((u128)z.hi+2)/3);
  }
  partlo[tid]=lo;parthi[tid]=hi;
 }
 u128 memlo=0,memhi=0;
 for(int i=0;i<nt;++i){memlo+=partlo[i];memhi+=parthi[i];}
 u64 rr[4],cc[4];mul_small_mod256(rr,(u64)weight);complement256(rr,cc);
 u64 glo,ghi;fraction_interval63(cc,glo,ghi);
 Interval u=pow2neg_interval(glo,ghi);
 if(u.hi>=SCALE64||u.lo==0){
  std::cout<<"{\"weight\":"<<weight<<",\"error\":\"terminal gap unresolvable\"}\n";
  return 2;
 }
 u64 numlo=SCALE64-u.hi;
 u64 delta_lo=(u64)(((u128)numlo<<FRAC)/u.hi);
 u64 numhi=SCALE64-u.lo;
 u64 delta_hi=(u64)((((u128)numhi<<FRAC)+u.lo-1)/u.lo);
 bool lower_exceeds=memlo>(u128)radius*delta_hi;
 bool upper_below=memhi<(u128)radius*delta_lo;
 long double lower_real=(long double)memlo/(long double)delta_hi;
 long double upper_real=(long double)memhi/(long double)delta_lo;
 std::cout<<"{\"weight\":"<<weight
  <<",\"radius\":"<<radius
  <<",\"memory_lo\":\""<<str_u128(memlo)<<"\""
  <<",\"memory_hi\":\""<<str_u128(memhi)<<"\""
  <<",\"delta_lo\":"<<delta_lo
  <<",\"delta_hi\":"<<delta_hi
  <<",\"lower_exceeds_radius_exact_integer\":"<<(lower_exceeds?1:0)
  <<",\"upper_below_radius_exact_integer\":"<<(upper_below?1:0)
  <<",\"lower_real_approx\":"<<(double)lower_real
  <<",\"upper_real_approx\":"<<(double)upper_real
  <<"}\n";
 return 0;
}
