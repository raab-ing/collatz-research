#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <vector>
#include <omp.h>
using u64=std::uint64_t;using u128=__uint128_t;
constexpr int PARTS=16;
static int L,W,SPLIT;
struct Task{u64 q=0,mask=0;int t=0,w=0;};
struct Entry{u64 y=0,mask=0;};
static u64 mod3,inv2pow;
static u64 mulmod(u64 a,u64 b,u64 m){return (u64)(((u128)a*b)%m);}
static u64 powmod(u64 a,u64 e,u64 m){u64 r=1%m;while(e){if(e&1)r=mulmod(r,a,m);a=mulmod(a,a,m);e>>=1;}return r;}
static inline bool positive(int t,int w){
 static u64 p3[64];static bool init=false;
 if(!init){p3[0]=1;for(int i=1;i<64;++i)p3[i]=p3[i-1]*3;init=true;}
 return p3[w]>=(1ULL<<t);
}
static inline void finish(const Task&task,std::vector<Entry>&out,int part){
 u64 y=mulmod(task.q,inv2pow,mod3);if(!y)y=mod3;
 if((y&(PARTS-1))==(u64)part)out.push_back({y,task.mask});
}
static void dfs(Task&task,std::vector<Entry>&out,int part){
 if(task.t==L){if(task.w==W)finish(task,out,part);return;}
 int rem=L-task.t;if(task.w>W||W-task.w>rem)return;
 for(int bit=1;bit>=0;--bit){
  int nt=task.t+1,nw=task.w+bit;
  if(!positive(nt,nw))continue;
  Task z=task;z.t=nt;z.w=nw;
  if(bit){z.mask|=1ULL<<task.t;z.q=(3*z.q+(1ULL<<task.t))%mod3;}
  dfs(z,out,part);
 }
}
static void collect(Task&task,std::vector<Task>&out){
 if(task.t==SPLIT||task.t==L){out.push_back(task);return;}
 int rem=L-task.t;if(task.w>W||W-task.w>rem)return;
 for(int bit=1;bit>=0;--bit){
  int nt=task.t+1,nw=task.w+bit;
  if(!positive(nt,nw))continue;
  task.mask|=u64(bit)<<task.t;
  u64 oq=task.q;if(bit)task.q=(3*task.q+(1ULL<<task.t))%mod3;
  int ot=task.t,ow=task.w;task.t=nt;task.w=nw;collect(task,out);task.t=ot;task.w=ow;task.q=oq;task.mask&=~(1ULL<<ot);
 }
}
int main(int argc,char**argv){
 if(argc<3){std::cerr<<"usage: L W\n";return 2;}
 L=atoi(argv[1]);W=atoi(argv[2]);SPLIT=std::min(16,L-1);
 mod3=1;for(int i=0;i<W;++i)mod3*=3;
 u64 inv2=(mod3+1)/2;inv2pow=powmod(inv2,L,mod3);
 Task root;std::vector<Task>tasks;collect(root,tasks);
 auto st=std::chrono::steady_clock::now();
 u64 total=0,collisions=0,maxmult=1;std::vector<Entry> examples;
 for(int part=0;part<PARTS;++part){
  int nt=omp_get_max_threads();std::vector<std::vector<Entry>> local(nt);
  #pragma omp parallel for schedule(dynamic,4)
  for(int i=0;i<(int)tasks.size();++i){int id=omp_get_thread_num();Task z=tasks[i];dfs(z,local[id],part);}
  std::vector<Entry> a;size_t sz=0;for(auto &v:local)sz+=v.size();a.reserve(sz);
  for(auto &v:local){a.insert(a.end(),v.begin(),v.end());std::vector<Entry>().swap(v);}
  total+=sz;std::sort(a.begin(),a.end(),[](const Entry&x,const Entry&y){return x.y<y.y;});
  for(size_t i=0;i<a.size();){
   size_t j=i+1;while(j<a.size()&&a[j].y==a[i].y)++j;
   u64 mult=j-i;if(mult>maxmult)maxmult=mult;
   if(mult>1){collisions+=mult-1;if(examples.size()<2000)for(size_t k=i;k<j&&examples.size()<2000;++k)examples.push_back(a[k]);}
   i=j;
  }
 }
 std::cout<<"{\"length\":"<<L<<",\"weight\":"<<W<<",\"count\":"<<total<<",\"residue_collisions\":"<<collisions<<",\"max_multiplicity\":"<<maxmult<<",\"examples\":[";
 bool first=true;for(auto&e:examples){if(!first)std::cout<<",";first=false;std::cout<<"{\"y\":"<<e.y<<",\"mask\":"<<e.mask<<"}";}
 std::cout<<"],\"seconds\":"<<std::chrono::duration<double>(std::chrono::steady_clock::now()-st).count()<<"}\n";
}
