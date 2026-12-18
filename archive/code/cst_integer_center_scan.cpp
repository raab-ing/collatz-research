#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <vector>
#include <string>
#include <omp.h>
using u64=std::uint64_t;using u128=__uint128_t;
constexpr int L=38,W=24,SPLIT=16,BINS=1600; // memory bins of width 1/16 up to 100
struct Task{std::array<unsigned char,L>bits{};int t=0,w=0;u128 q=0;};
struct Bin{u64 count=0,minY=0;std::array<unsigned char,L>bits{};long double minM=0,maxM=0;};
struct Local{u64 count=0;long double sumM=0;u64 icount=0;std::vector<std::pair<u64,std::array<unsigned char,L>>> icenters;Bin bins[BINS];u64 smallY[2048]={0};u64 minY=0;std::array<unsigned char,L>minYbits{};};
static u64 mod3,inv2pow;
static u64 mulmod(u64 a,u64 b,u64 m){return (u64)(((u128)a*b)%m);}
static u64 powmod(u64 a,u64 e,u64 m){u64 r=1%m;while(e){if(e&1)r=mulmod(r,a,m);a=mulmod(a,a,m);e>>=1;}return r;}
static inline bool positive(int t,int w){
 static u64 p3[64];static bool init=false;
 if(!init){p3[0]=1;for(int i=1;i<64;++i)p3[i]=p3[i-1]*3;init=true;}
 return p3[w]>=(1ULL<<t);
}
static inline void finish(Task&task,Local&lo){
 ++lo.count;
 long double mem=(long double)task.q/(long double)mod3;
 lo.sumM+=mem;
 u64 H=mod3-(1ULL<<L);
 if(task.q%H==0){++lo.icount;if(lo.icenters.size()<20)lo.icenters.push_back(std::make_pair((u64)(task.q/H),task.bits));}
 int bi=(int)(mem*16.0L);if(bi<0)bi=0;if(bi>=BINS)bi=BINS-1;
 Bin&b=lo.bins[bi];++b.count;
 if(!b.minM||mem<b.minM)b.minM=mem;
 if(mem>b.maxM)b.maxM=mem;
 u64 y=mulmod((u64)(task.q%mod3),inv2pow,mod3);if(!y)y=mod3;
 if(y<2048)++lo.smallY[y];
 if(!lo.minY||y<lo.minY){lo.minY=y;lo.minYbits=task.bits;}
 if(!b.minY||y<b.minY){b.minY=y;b.bits=task.bits;}
}
static void dfs(Task&task,Local&lo){
 if(task.t==L){if(task.w==W)finish(task,lo);return;}
 int rem=L-task.t;
 if(task.w>W||W-task.w>rem)return;
 for(int bit=1;bit>=0;--bit){
  int nt=task.t+1,nw=task.w+bit;
  if(!positive(nt,nw))continue;
  unsigned char old=task.bits[task.t];task.bits[task.t]=bit;
  u128 oq=task.q;if(bit)task.q=3*task.q+(u128(1)<<task.t);
  int ot=task.t,ow=task.w;task.t=nt;task.w=nw;
  dfs(task,lo);
  task.t=ot;task.w=ow;task.q=oq;task.bits[ot]=old;
 }
}
static void collect(Task&task,std::vector<Task>&out){
 if(task.t==SPLIT||task.t==L){out.push_back(task);return;}
 int rem=L-task.t;if(task.w>W||W-task.w>rem)return;
 for(int bit=1;bit>=0;--bit){
  int nt=task.t+1,nw=task.w+bit;
  if(!positive(nt,nw))continue;
  task.bits[task.t]=bit;u128 oq=task.q;if(bit)task.q=3*task.q+(u128(1)<<task.t);
  int ot=task.t,ow=task.w;task.t=nt;task.w=nw;collect(task,out);task.t=ot;task.w=ow;task.q=oq;task.bits[ot]=0;
 }
}
int main(){
 mod3=1;for(int i=0;i<W;++i)mod3*=3;
 u64 inv2=(mod3+1)/2;inv2pow=powmod(inv2,L,mod3);
 Task root;std::vector<Task>tasks;collect(root,tasks);
 int nt=omp_get_max_threads();std::vector<Local>ls(nt);
 auto st=std::chrono::steady_clock::now();
 #pragma omp parallel for schedule(dynamic,4)
 for(int i=0;i<(int)tasks.size();++i){int id=omp_get_thread_num();Task z=tasks[i];dfs(z,ls[id]);}
 double sec=std::chrono::duration<double>(std::chrono::steady_clock::now()-st).count();
 Local all;
 for(auto &lo:ls){
  all.count+=lo.count;all.sumM+=lo.sumM;all.icount+=lo.icount;for(auto z:lo.icenters)if(all.icenters.size()<50)all.icenters.push_back(z);
  for(int i=0;i<BINS;++i){
   all.bins[i].count+=lo.bins[i].count;
   if(lo.bins[i].minY&&(!all.bins[i].minY||lo.bins[i].minY<all.bins[i].minY)){all.bins[i].minY=lo.bins[i].minY;all.bins[i].bits=lo.bins[i].bits;}
   if(lo.bins[i].count){
    if(!all.bins[i].minM||lo.bins[i].minM<all.bins[i].minM)all.bins[i].minM=lo.bins[i].minM;
    if(lo.bins[i].maxM>all.bins[i].maxM)all.bins[i].maxM=lo.bins[i].maxM;
   }
  }
  for(int i=0;i<2048;++i)all.smallY[i]+=lo.smallY[i];
  if(lo.minY&&(!all.minY||lo.minY<all.minY)){all.minY=lo.minY;all.minYbits=lo.minYbits;}
 }
 std::cout<<"{\"length\":"<<L<<",\"weight\":"<<W<<",\"count\":"<<all.count<<",\"mean_memory\":"<<(double)(all.sumM/(long double)all.count)<<",\"min_endpoint_residue\":"<<all.minY<<",\"integer_center_count\":"<<all.icount<<",\"integer_centers\":[";
 bool firstic=true;for(auto z:all.icenters){if(!firstic)std::cout<<",";firstic=false;std::cout<<"{\"center\":"<<z.first<<",\"bits\":\"";for(auto zz:z.second)std::cout<<(int)zz;std::cout<<"\"}";}
 std::cout<<"],\"memory_bin_width\":0.0625,\"bins\":[";
 bool first=true;
 for(int i=0;i<BINS;++i)if(all.bins[i].count){
  if(!first)std::cout<<",";first=false;
  std::cout<<"{\"bin\":"<<i<<",\"count\":"<<all.bins[i].count<<",\"minY\":"<<all.bins[i].minY<<",\"minM\":"<<(double)all.bins[i].minM<<",\"maxM\":"<<(double)all.bins[i].maxM<<",\"bits\":\"";
  for(auto z:all.bins[i].bits)std::cout<<(int)z;std::cout<<"\"}";
 }
 std::cout<<"],\"small_endpoint_counts\":[";
 first=true;for(int i=1;i<2048;++i)if(all.smallY[i]){if(!first)std::cout<<",";first=false;std::cout<<"{\"Y\":"<<i<<",\"count\":"<<all.smallY[i]<<"}";}
 std::cout<<"],\"seconds\":"<<sec<<"}\n";
}
