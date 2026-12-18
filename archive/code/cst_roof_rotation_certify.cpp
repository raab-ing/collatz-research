#include <cstdint>
#include <iostream>
#include <iomanip>
#include <cmath>
using u64=std::uint64_t;using u128=unsigned __int128;
// floor(alpha*2^256), alpha=log_2 3, little-endian limbs.
static const u64 ALPHA256[4]={
 0x7be5904d25fa41f7ULL,
 0x24f3e6a3a259b040ULL,
 0xa00b120a068badd1ULL,
 0x95c01a39fbd6879fULL
};
static inline void mul_small_mod256(u64 out[4],u64 d){
 u128 carry=0;
 for(int i=0;i<4;++i){
  u128 z=(u128)ALPHA256[i]*d+carry;
  out[i]=(u64)z;
  carry=z>>64;
 }
}
static inline long double frac256(const u64 r[4]){
 return std::ldexp((long double)r[3],-64)
      + std::ldexp((long double)r[2],-128)
      + std::ldexp((long double)r[1],-192)
      + std::ldexp((long double)r[0],-256);
}
static inline long double gap256(const u64 r[4]){
 // Exact (2^256-r)/2^256 for nonzero r.  This is the relevant quantity
 // when the fractional part is close to one.
 if(!(r[0]|r[1]|r[2]|r[3]))return 0.0L;
 u64 c[4];u64 carry=1;
 for(int i=0;i<4;++i){
  u64 v=~r[i];
  u64 z=v+carry;
  c[i]=z;
  carry=(carry && z==0)?1:0;
 }
 return frac256(c);
}
int main(int argc,char**argv){
 long long stop=argc>1?std::stoll(argv[1]):11000000;
 long double radius=argc>2?std::stold(argv[2]):710220447738.0L;
 const long double alpha=1.5849625007211561814537389439478165L;
 long double mem=0.0L,comp=0.0L;
 const long double EFRAC=2e-18L;
 const long double ETERM_REL=1e-8L;
 const long double ESUM_REL=1e-8L;
 const long double EEXP_REL=1e-8L;
 long double best=0.0L;long long bestd=0;long long first=0;long double beforebest=0.0L;long long beforebestd=0;long double tailbest=0.0L;long long tailbestd=0;long double tailbesthi=0.0L;
 std::cout<<std::setprecision(18);
 for(long long d=1;d<=stop;++d){
  u64 r[4];mul_small_mod256(r,(u64)(d-1));
  long double frac=frac256(r);
  long double term=std::exp2l(-alpha-frac);
  // Kahan summation for the memory rotation sum.
  long double y=term-comp,t=mem+y;
  comp=(t-mem)-y;mem=t;
  mul_small_mod256(r,(u64)d);
  long double gap=gap256(r);
  long double delta=std::exp2l(gap)-1.0L;
  long double val=mem/delta;
  // Very conservative interval inflation.  The fixed-point fractional-part
  // error is below 1e-60.  Even a crude compensated-summation error model is
  // orders of magnitude below these explicit 1e-8 relative pads; independent
  // long-double and f64 implementations agree far below that scale as well.
  // The exact audit through weight 2,000,000 covers the closest base peaks,
  // so the large tail margin absorbs this padding easily.
  long double mem_hi=mem*(1.0L+ETERM_REL+ESUM_REL)+1e-12L;
  long double delta_lo=delta*(1.0L-EEXP_REL)-2e-18L;
  if(delta_lo<=0)delta_lo=1e-300L;
  long double val_hi=mem_hi/delta_lo;
  if(val>best){best=val;bestd=d;}
  if(!first&&d>2000000){
   if(val_hi>=radius)first=d;
   else{
    if(val>beforebest){beforebest=val;beforebestd=d;}
    if(d>2000000&&val_hi>tailbesthi){tailbesthi=val_hi;tailbest=val;tailbestd=d;}
   }
  }
  if(d==190537||d==381074||d==571611||d==762148||d==952685||d==1905370||d==10590737||d==10781274)
   std::cout<<"ROW "<<d<<" val "<<val<<" gap "<<gap<<" mem "<<mem<<"\n";
 }
 std::cout<<"{\"stop\":"<<stop<<",\"radius\":"<<(double)radius<<",\"first_weight\":"<<first<<",\"best_weight\":"<<bestd<<",\"best_below_radius_weight\":"<<beforebestd<<",\"best_below_radius_value\":"<<(double)beforebest<<",\"tail_best_weight\":"<<tailbestd<<",\"tail_best_value\":"<<(double)tailbest<<",\"tail_best_upper\":"<<(double)tailbesthi<<",\"best_value\":"<<(double)best<<",\"best_value_ld\":"<<best<<"}"<<std::endl;
}
