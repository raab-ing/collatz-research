#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <vector>
#include <string>
#include <omp.h>

using u64=std::uint64_t;
using u128=__uint128_t;
constexpr int L=38,W=24,LSUF=27,WSUF=17,SPLIT=16,NB=64;

struct Task{std::array<unsigned char,L> bits;int t,w;u128 q;};
struct Best{
 u64 a=0,xp=0,vp=0;u128 xc=0,floorq=0;long double ratio=0;int clearance=0;std::array<unsigned char,L> bits{};
 bool set=false;
};
struct Local{
 u64 count=0,zero_lift=0;
 Best min_a,min_xp,min_xc,min_ratio;
 u64 bin_count[NB]={0};
 u64 bin_min_a[NB];
 u64 small_a_min_xp=0;Best small_a_best;std::vector<Best> tiny_lifts;u64 minY=0;std::array<unsigned char,L> minY_bits{};u64 smallY[1024]={0};
 Local(){for(int i=0;i<NB;++i)bin_min_a[i]=0;}
};
static u64 prefix_mod,suffix_mod,inv3w_prefix,inv3w_suffix,x_suffix;
static u128 q_suffix,pow3w,pow3s,pow3t,modt,Dtot;
static u64 ternary_mod,inv2pow_prefix;

static std::string u128str(u128 x){if(!x)return "0";std::string s;while(x){s.push_back('0'+x%10);x/=10;}std::reverse(s.begin(),s.end());return s;}
static int bitlen128(u128 x){int n=0;while(x){++n;x>>=1;}return n;}
static u64 modinv_pow2(u64 a){u64 x=1;for(int i=0;i<6;++i)x*=2-a*x;return x;}
static u64 mulmod(u64 a,u64 b,u64 m){return (u64)(((u128)a*b)%m);}
static u64 powmod(u64 a,u64 e,u64 m){u64 r=1%m;while(e){if(e&1)r=mulmod(r,a,m);a=mulmod(a,a,m);e>>=1;}return r;}
static u64 pow3u(int n){u64 x=1;for(int i=0;i<n;++i)x*=3;return x;}
static u128 pow3u128(int n){u128 x=1;for(int i=0;i<n;++i)x*=3;return x;}
static inline bool positive_prefix(int t,int w){
 // coefficients are never exactly 1 because log2(3) is irrational; u64 exact in this range
 u64 p3=1;for(int i=0;i<w;++i)p3*=3;
 return t<63 && p3>=(1ULL<<t);
}
static inline void update_best(Best&b,u64 a,u64 xp,u64 vp,u128 xc,u128 floorq,long double ratio,int clear,const std::array<unsigned char,L>&bits){
 b.a=a;b.xp=xp;b.vp=vp;b.xc=xc;b.floorq=floorq;b.ratio=ratio;b.clearance=clear;b.bits=bits;b.set=true;
}
static inline void process(Task&task,u128 q,Local&lo){
 ++lo.count;
 u64 qm=(u64)(q&(prefix_mod-1));
 u64 xp=(u64)(((u128)(prefix_mod-qm)*inv3w_prefix)&(prefix_mod-1));if(!xp)xp=prefix_mod;
 u64 vp=(u64)((pow3w*xp+q)>>L);
 u64 diff=(x_suffix+suffix_mod-(vp&(suffix_mod-1)))&(suffix_mod-1);
 u64 a=(u64)(((u128)diff*inv3w_suffix)&(suffix_mod-1));
 u128 xc=(u128)xp+((u128)prefix_mod)*a;
 u128 qc=pow3s*q+((u128)prefix_mod)*q_suffix;
 u128 floorq=qc/Dtot;
 long double ratio=(long double)xc/(long double)(floorq?floorq:1);
 int clear=bitlen128(xc)-bitlen128(floorq);
 u64 Y=mulmod((u64)(q%ternary_mod),inv2pow_prefix,ternary_mod);if(!Y)Y=ternary_mod;
 if(Y<1024)++lo.smallY[Y];
 if(!lo.minY||Y<lo.minY){lo.minY=Y;lo.minY_bits=task.bits;}
 if(!lo.min_ratio.set||ratio<lo.min_ratio.ratio)update_best(lo.min_ratio,a,xp,vp,xc,floorq,ratio,clear,task.bits);
 if(!lo.min_a.set||a<lo.min_a.a)update_best(lo.min_a,a,xp,vp,xc,floorq,ratio,clear,task.bits);
 if(!lo.min_xp.set||xp<lo.min_xp.xp)update_best(lo.min_xp,a,xp,vp,xc,floorq,ratio,clear,task.bits);
 if(!lo.min_xc.set||xc<lo.min_xc.xc)update_best(lo.min_xc,a,xp,vp,xc,floorq,ratio,clear,task.bits);
 if(a==0)++lo.zero_lift;
 if(a<=20&&lo.tiny_lifts.size()<1000){Best b;update_best(b,a,xp,vp,xc,floorq,ratio,clear,task.bits);lo.tiny_lifts.push_back(b);}
 if(a<1024&&(!lo.small_a_best.set||xp<lo.small_a_best.xp))update_best(lo.small_a_best,a,xp,vp,xc,floorq,ratio,clear,task.bits);
 int xb=bitlen128(xp);if(xb<NB){++lo.bin_count[xb];if(!lo.bin_min_a[xb]||a<lo.bin_min_a[xb])lo.bin_min_a[xb]=a;}
}
static void dfs_continue(Task&task,u128 q,Local&lo){
 int t=task.t,w=task.w;
 if(t==L){if(w==W)process(task,q,lo);return;}
 int rem=L-t;
 if(w>W||W-w>rem)return;
 for(int b=1;b>=0;--b){
  int nw=w+b,nt=t+1;
  if(!positive_prefix(nt,nw))continue;
  unsigned char old=task.bits[t];task.bits[t]=b;
  u128 nq=b?3*q+(u128(1)<<t):q;
  int ot=task.t,ow=task.w;task.t=nt;task.w=nw;
  dfs_continue(task,nq,lo);
  task.t=ot;task.w=ow;task.bits[t]=old;
 }
}
static void collect(Task&task,u128 q,std::vector<Task>&out){
 int t=task.t,w=task.w;
 if(t==SPLIT||t==L){out.push_back(task);return;}
 int rem=L-t;if(w>W||W-w>rem)return;
 for(int b=1;b>=0;--b){
  int nw=w+b,nt=t+1;
  if(!positive_prefix(nt,nw))continue;
  task.bits[t]=b;
  u128 nq=b?3*q+(u128(1)<<t):q;
  int ot=task.t,ow=task.w;u128 oq=task.q;task.t=nt;task.w=nw;task.q=nq;
  collect(task,nq,out);
  task.t=ot;task.w=ow;task.q=oq;task.bits[t]=0;
 }
}
static void print_best(const char*name,const Best&b){
 std::cout<<",\""<<name<<"\":{\"a\":"<<b.a<<",\"x_prefix\":"<<b.xp<<",\"v_prefix\":"<<b.vp
  <<",\"x_concat\":\""<<u128str(b.xc)<<"\",\"floor\":\""<<u128str(b.floorq)<<"\",\"ratio\":"<<(double)b.ratio
  <<",\"clearance\":"<<b.clearance<<",\"bits\":\"";
 for(unsigned char z:b.bits)std::cout<<(int)z;std::cout<<"\"}";
}
int main(){
 prefix_mod=1ULL<<L;suffix_mod=1ULL<<LSUF;
 inv3w_prefix=modinv_pow2(pow3u(W));inv3w_suffix=modinv_pow2(pow3u(WSUF));
 std::string bs="110110111111001111000101010";
 u128 qb=0;for(int i=0;i<LSUF;++i)if(bs[i]=='1')qb=3*qb+(u128(1)<<i);
 q_suffix=qb;
 u64 qm=(u64)(q_suffix&(suffix_mod-1));
 x_suffix=(u64)(((u128)(suffix_mod-qm)*inv3w_suffix)&(suffix_mod-1));if(!x_suffix)x_suffix=suffix_mod;
 pow3w=pow3u128(W);pow3s=pow3u128(WSUF);pow3t=pow3u128(W+WSUF);modt=(u128)1<<(L+LSUF);Dtot=modt-pow3t;
 ternary_mod=(u64)pow3w;u64 inv2=(ternary_mod+1)/2;inv2pow_prefix=powmod(inv2,L,ternary_mod);
 Task root{};root.t=0;root.w=0;root.q=0;root.bits.fill(0);
 std::vector<Task> tasks;collect(root,0,tasks);
 int nt=omp_get_max_threads();std::vector<Local> locals(nt);
 auto st=std::chrono::steady_clock::now();
 #pragma omp parallel for schedule(dynamic,4)
 for(int i=0;i<(int)tasks.size();++i){
  int id=omp_get_thread_num();Task task=tasks[i];dfs_continue(task,task.q,locals[id]);
 }
 double sec=std::chrono::duration<double>(std::chrono::steady_clock::now()-st).count();
 Local all;
 for(auto &lo:locals){
  all.count+=lo.count;all.zero_lift+=lo.zero_lift;
  for(int i=0;i<NB;++i){all.bin_count[i]+=lo.bin_count[i];if(lo.bin_min_a[i]&&(!all.bin_min_a[i]||lo.bin_min_a[i]<all.bin_min_a[i]))all.bin_min_a[i]=lo.bin_min_a[i];}
  auto merge=[&](Best&dst,const Best&src,auto less){if(src.set&&(!dst.set||less(src,dst)))dst=src;};
  merge(all.min_a,lo.min_a,[](auto&a,auto&b){return a.a<b.a;});
  merge(all.min_xp,lo.min_xp,[](auto&a,auto&b){return a.xp<b.xp;});
  merge(all.min_xc,lo.min_xc,[](auto&a,auto&b){return a.xc<b.xc;});
  merge(all.min_ratio,lo.min_ratio,[](auto&a,auto&b){return a.ratio<b.ratio;});
  merge(all.small_a_best,lo.small_a_best,[](auto&a,auto&b){return a.xp<b.xp;});
  all.tiny_lifts.insert(all.tiny_lifts.end(),lo.tiny_lifts.begin(),lo.tiny_lifts.end());
  if(lo.minY&&(!all.minY||lo.minY<all.minY)){all.minY=lo.minY;all.minY_bits=lo.minY_bits;}
  for(int ii=0;ii<1024;++ii)all.smallY[ii]+=lo.smallY[ii];
 }
 std::cout<<"{\"count\":"<<all.count<<",\"tasks\":"<<tasks.size()<<",\"suffix_x\":"<<x_suffix<<",\"zero_lift_count\":"<<all.zero_lift;
 print_best("min_lift",all.min_a);print_best("min_prefix_realizer",all.min_xp);print_best("min_concat_realizer",all.min_xc);print_best("best_ratio",all.min_ratio);print_best("small_lift_min_prefix",all.small_a_best);
 std::cout<<",\"min_endpoint_residue\":{\"Y\":"<<all.minY<<",\"bits\":\"";
 for(unsigned char z:all.minY_bits)std::cout<<(int)z;
 std::cout<<"\"},\"small_endpoint_counts\":[";
 bool firstY=true;for(int ii=1;ii<1024;++ii)if(all.smallY[ii]){if(!firstY)std::cout<<",";firstY=false;std::cout<<"{\"Y\":"<<ii<<",\"count\":"<<all.smallY[ii]<<"}";}
 std::cout<<"]";
 std::cout<<",\"tiny_lifts\":[";
 std::sort(all.tiny_lifts.begin(),all.tiny_lifts.end(),[](const Best&a,const Best&b){return a.a<b.a||(a.a==b.a&&a.xp<b.xp);});
 for(size_t ii=0;ii<all.tiny_lifts.size();++ii){const Best&b=all.tiny_lifts[ii];if(ii)std::cout<<",";std::cout<<"{\"a\":"<<b.a<<",\"x_prefix\":"<<b.xp<<",\"x_concat\":\""<<u128str(b.xc)<<"\",\"floor\":\""<<u128str(b.floorq)<<"\",\"ratio\":"<<(double)b.ratio<<",\"bits\":\"";for(unsigned char z:b.bits)std::cout<<(int)z;std::cout<<"\"}";}
 std::cout<<"]";
 std::cout<<",\"xprefix_bitlength_bins\":[";
 bool first=true;for(int i=0;i<39;++i)if(all.bin_count[i]){if(!first)std::cout<<",";first=false;std::cout<<"{\"bits\":"<<i<<",\"count\":"<<all.bin_count[i]<<",\"min_lift\":"<<all.bin_min_a[i]<<"}";}
 std::cout<<"],\"seconds\":"<<sec<<"}\n";
}
