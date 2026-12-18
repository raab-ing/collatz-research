#include <iostream>
#include <vector>
#include <thread>
#include <cstdint>
#include <algorithm>
using u128=unsigned __int128;

struct Res{uint64_t first=0;uint64_t hits=0;u128 endpoint=0;};

static void scan(uint64_t lo,uint64_t hi,int L,int W,const std::vector<u128>&p3,Res&r){
 for(uint64_t seed=lo;seed<=hi;seed+=2){
  u128 v=seed;int wt=0;bool ok=true;
  for(int t=0;t<L;t++){
   bool bit=(v&1)!=0;wt+=bit;int pl=t+1;
   if(wt>W||wt+(L-pl)<W||(pl<L&&!(p3[wt]>((u128)1<<pl)))){ok=false;break;}
   v=bit?(3*v+1)/2:v/2;
  }
  if(ok&&wt==W){r.hits++;if(!r.first){r.first=seed;r.endpoint=v;}}
  if(seed+2<seed)break;
 }
}

int main(int argc,char**argv){
 if(argc<4){std::cerr<<"usage: uplift_first_scan L W LIMIT [THREADS]\n";return 2;}
 int L=std::atoi(argv[1]),W=std::atoi(argv[2]);uint64_t limit=std::stoull(argv[3]);
 unsigned nt=argc>4?(unsigned)std::atoi(argv[4]):std::thread::hardware_concurrency();if(!nt)nt=1;
 std::vector<u128>p3(W+2);p3[0]=1;for(int i=1;i<=W+1;i++)p3[i]=p3[i-1]*3;
 if(!(((u128)1<<L)<p3[W]&&p3[W]<((u128)1<<(L+1)))){std::cerr<<"not overcritical scale\n";return 2;}
 uint64_t odds=(limit+1)/2,blocks=nt*16,per=(odds+blocks-1)/blocks;
 std::vector<Res> rr(nt);std::vector<std::thread> ts;
 for(unsigned z=0;z<nt;z++)ts.emplace_back([&,z]{
  for(uint64_t b=z;b<blocks;b+=nt){
   uint64_t i0=b*per;if(i0>=odds)break;uint64_t i1=std::min(odds,(b+1)*per)-1;
   scan(2*i0+1,2*i1+1,L,W,p3,rr[z]);
  }
 });
 for(auto&t:ts)t.join();
 Res all;for(auto&r:rr){all.hits+=r.hits;if(r.first&&(!all.first||r.first<all.first)){all.first=r.first;all.endpoint=r.endpoint;}}
 std::cout<<"L "<<L<<" W "<<W<<" limit "<<limit<<" hits "<<all.hits;
 if(all.first){std::cout<<" first "<<all.first<<" endpoint "<<(uint64_t)all.endpoint;}
 std::cout<<"\n";
}
