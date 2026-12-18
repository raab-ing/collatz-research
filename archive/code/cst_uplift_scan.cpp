#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <vector>
#include <string>

using u64=std::uint64_t;
using u128=__uint128_t;

static int L,W,LSUF,WSUF;
static u64 prefix_mod, suffix_mod, inv3w_prefix, inv3w_suffix;
static u64 x_suffix, q_suffix64;
static u128 q_suffix;
static u64 count_leaves=0;
static std::vector<int> bits, best_bits;
static u64 best_a=0, best_xp=0, best_vp=0;
static u128 best_xconcat=0, best_floor=0;
static long double best_ratio=1e100L;
static int best_clearance=1000000;
static u64 mina=0,minas_xp=0,minas_vp=0;
static u128 minas_xconcat=0,minas_floor=0;
static std::vector<int> mina_bits;
static long double minas_ratio=0;

static std::string u128str(u128 x){
 if(!x)return "0";std::string s;while(x){s.push_back('0'+(int)(x%10));x/=10;}std::reverse(s.begin(),s.end());return s;
}
static int bitlen128(u128 x){int n=0;while(x){++n;x>>=1;}return n;}
static u64 modinv_pow2(u64 a){
 u64 x=1;for(int i=0;i<6;++i)x*=2-a*x;return x;
}
static u64 correction_bits(const std::vector<int>& b){
 u128 q=0;int l=(int)b.size();
 for(int i=0;i<l;++i)if(b[i])q=3*q+(u128(1)<<i);
 return (u64)q;
}
static inline void process(u128 q,u64 inv3w_suf){
 ++count_leaves;
 u64 qm=(u64)(q&(prefix_mod-1));
 u64 xp=(u64)(((u128)(prefix_mod-qm)*inv3w_prefix)&(prefix_mod-1));
 if(xp==0)xp=prefix_mod;
 u128 endnum=(u128)inv3w_prefix; // placeholder overwritten below
 u128 pow3w=1;for(int i=0;i<W;++i)pow3w*=3;
 u128 vp128=(pow3w*xp+q)>>L;
 u64 vp=(u64)vp128;
 u64 diff=(x_suffix + suffix_mod - (vp&(suffix_mod-1)))&(suffix_mod-1);
 u64 a=(u64)(((u128)diff*inv3w_suf)&(suffix_mod-1));
 u128 xc=(u128)xp+((u128)prefix_mod)*a;
 // concatenated correction: 3^wsuf qP + 2^L qB
 u128 pow3s=1;for(int i=0;i<WSUF;++i)pow3s*=3;
 u128 qc=pow3s*q+((u128)prefix_mod)*q_suffix;
 int totalW=W+WSUF,totalL=L+LSUF;
 u128 pow3t=1;for(int i=0;i<totalW;++i)pow3t*=3;
 u128 modt=(u128)1<<totalL;
 u128 D=modt-pow3t;
 u128 floorq=qc/D;
 long double ratio=(long double)xc/std::max((u128)1,floorq);
 int clear=bitlen128(xc)-bitlen128(floorq);
 if(ratio<best_ratio){
  best_ratio=ratio;best_a=a;best_xp=xp;best_vp=vp;best_xconcat=xc;best_floor=floorq;best_clearance=clear;best_bits=bits;
 }
 if(mina==0||a<mina){
  mina=a;minas_xp=xp;minas_vp=vp;minas_xconcat=xc;minas_floor=floorq;mina_bits=bits;minas_ratio=ratio;
 }
}
static void dfs(int t,int w,u128 q){
 // t zero-based next position; positivity invariant already holds through t bits
 if(t==L){
  if(w==W)process(q,inv3w_suffix);
  return;
 }
 int rem=L-t;
 if(w>W||W-w>rem)return;
 for(int b=1;b>=0;--b){
  int nw=w+b,nt=t+1;
  // coefficient positivity at this prefix: 3^nw >= 2^nt
  bool ok=true;
  if(nw<=31){
   u64 p3=1;for(int i=0;i<nw;++i)p3*=3;
   ok=(nt<63)?p3>=(1ULL<<nt):false;
  } else {
   // compare using long double is sufficient here because powers of 2 and 3 never meet
   ok=(nw*1.584962500721156181L>=nt);
  }
  if(!ok)continue;
  bits[t]=b;
  dfs(nt,nw,b?(3*q+(u128(1)<<t)):q);
 }
}
int main(){
 L=38;W=24;LSUF=27;WSUF=17;
 prefix_mod=1ULL<<L;
 suffix_mod=1ULL<<LSUF;
 inv3w_prefix=modinv_pow2([]{u64 x=1;for(int i=0;i<W;++i)x*=3;return x;}());
 inv3w_suffix=modinv_pow2([]{u64 x=1;for(int i=0;i<WSUF;++i)x*=3;return x;}());
 std::string bs="110110111111001111000101010";
 std::vector<int> bb;for(char c:bs)bb.push_back(c=='1');
 q_suffix64=correction_bits(bb);q_suffix=q_suffix64;
 // least suffix realizer
 u64 qm=(u64)(q_suffix&(suffix_mod-1));
 x_suffix=(u64)(((u128)(suffix_mod-qm)*inv3w_suffix)&(suffix_mod-1));
 if(x_suffix==0)x_suffix=suffix_mod;
 bits.assign(L,0);
 auto st=std::chrono::steady_clock::now();
 dfs(0,0,0);
 double sec=std::chrono::duration<double>(std::chrono::steady_clock::now()-st).count();
 std::cout<<"{\"count\":"<<count_leaves<<",\"suffix_x\":"<<x_suffix
  <<",\"min_lift\":{\"a\":"<<mina<<",\"x_prefix\":"<<minas_xp<<",\"v_prefix\":"<<minas_vp
  <<",\"x_concat\":\""<<u128str(minas_xconcat)<<"\",\"floor\":\""<<u128str(minas_floor)<<"\",\"ratio\":"<<(double)minas_ratio<<",\"bits\":\"";
 for(int b:mina_bits)std::cout<<b;
 std::cout<<"\"},\"best_ratio\":{\"a\":"<<best_a<<",\"x_prefix\":"<<best_xp<<",\"v_prefix\":"<<best_vp
  <<",\"x_concat\":\""<<u128str(best_xconcat)<<"\",\"floor\":\""<<u128str(best_floor)<<"\",\"ratio\":"<<(double)best_ratio
  <<",\"clearance\":"<<best_clearance<<",\"bits\":\"";
 for(int b:best_bits)std::cout<<b;
 std::cout<<"\"},\"seconds\":"<<sec<<"}\n";
}
