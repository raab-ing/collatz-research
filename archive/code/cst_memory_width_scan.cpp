#include <cstdint>
#include <iostream>
#include <vector>
#include <omp.h>
using u64=std::uint64_t;using u128=__uint128_t;
static int L,W,SPLIT;
struct Task{u128 q=0;int t=0,w=0;};
struct Local{long double mn=-1,mx=0;u64 count=0;};
static inline bool positive(int t,int w){
 static u64 p3[64];static bool init=false;
 if(!init){p3[0]=1;for(int i=1;i<64;++i)p3[i]=p3[i-1]*3;init=true;}
 return p3[w]>=(1ULL<<t);
}
static u64 mod3;
static void dfs(Task&task,Local&lo){
 if(task.t==L){if(task.w==W){++lo.count;long double m=(long double)task.q/(long double)mod3;if(lo.mn<0||m<lo.mn)lo.mn=m;if(m>lo.mx)lo.mx=m;}return;}
 int rem=L-task.t;if(task.w>W||W-task.w>rem)return;
 for(int bit=1;bit>=0;--bit){
  int nt=task.t+1,nw=task.w+bit;if(!positive(nt,nw))continue;
  Task z=task;z.t=nt;z.w=nw;if(bit)z.q=3*z.q+(u128(1)<<task.t);dfs(z,lo);
 }
}
static void collect(Task&task,std::vector<Task>&out){
 if(task.t==SPLIT||task.t==L){out.push_back(task);return;}
 int rem=L-task.t;if(task.w>W||W-task.w>rem)return;
 for(int bit=1;bit>=0;--bit){
  int nt=task.t+1,nw=task.w+bit;if(!positive(nt,nw))continue;
  u128 oq=task.q;if(bit)task.q=3*task.q+(u128(1)<<task.t);
  int ot=task.t,ow=task.w;task.t=nt;task.w=nw;collect(task,out);task.t=ot;task.w=ow;task.q=oq;
 }
}
int main(int argc,char**argv){
 if(argc<3)return 2;L=atoi(argv[1]);W=atoi(argv[2]);SPLIT=std::min(16,L-1);
 mod3=1;for(int i=0;i<W;++i)mod3*=3;
 Task root;std::vector<Task>tasks;collect(root,tasks);
 int nt=omp_get_max_threads();std::vector<Local>ls(nt);
 #pragma omp parallel for schedule(dynamic,4)
 for(int i=0;i<(int)tasks.size();++i){int id=omp_get_thread_num();Task z=tasks[i];dfs(z,ls[id]);}
 Local all;for(auto&lo:ls){all.count+=lo.count;if(lo.mn>=0&&(all.mn<0||lo.mn<all.mn))all.mn=lo.mn;if(lo.mx>all.mx)all.mx=lo.mx;}
 std::cout<<"{\"length\":"<<L<<",\"weight\":"<<W<<",\"count\":"<<all.count<<",\"min_memory\":"<<(double)all.mn<<",\"max_memory\":"<<(double)all.mx<<",\"width\":"<<(double)(all.mx-all.mn)<<"}\n";
}
