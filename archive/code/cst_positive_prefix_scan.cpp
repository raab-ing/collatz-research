#include <iostream>
#include <vector>
#include <algorithm>
#include <omp.h>
#include <boost/multiprecision/cpp_int.hpp>
using boost::multiprecision::cpp_int;

int main(int argc,char**argv){
 if(argc<3){std::cerr<<"usage: seed_bound cap\n";return 2;}
 long long bound=std::stoll(argv[1]);
 int cap=std::stoi(argv[2]);
 std::vector<cpp_int> p3(cap+2);p3[0]=1;for(int i=1;i<(int)p3.size();++i)p3[i]=p3[i-1]*3;
 int threads=omp_get_max_threads();
 std::vector<int> bestlen(threads,0);std::vector<long long> bestseed(threads,0);
 std::vector<std::vector<int>> hist(threads,std::vector<int>(cap+1,0));
 #pragma omp parallel for schedule(static)
 for(long long seed=1;seed<bound;seed+=2){
  int tid=omp_get_thread_num();
  cpp_int value=seed;
  int weight=0,positive=cap;
  for(int t=1;t<=cap;++t){
   bool bit=(value&1)!=0;
   weight+=bit;
   if(p3[weight] < (cpp_int(1)<<t)){positive=t-1;break;}
   value = bit ? (3*value+1)/2 : value/2;
  }
  hist[tid][positive]++;
  if(positive>bestlen[tid]){bestlen[tid]=positive;bestseed[tid]=seed;}
 }
 int best=0;long long seedbest=0;
 std::vector<int> merged(cap+1,0);
 for(int i=0;i<threads;++i){
  if(bestlen[i]>best){best=bestlen[i];seedbest=bestseed[i];}
  for(int j=0;j<=cap;++j)merged[j]+=hist[i][j];
 }
 long long survivors=0;
 std::cout<<"{\"seed_bound\":"<<bound<<",\"cap\":"<<cap<<",\"max_positive_prefix_length\":"<<best<<",\"argmax_seed\":"<<seedbest<<",\"survival_tail\":[";
 bool first=true;
 for(int j=0;j<=cap;++j){
  survivors+=merged[j];
 }
 for(int j=cap;j>=0;--j){
  // recompute suffix on the fly below in Python; here emit raw histogram instead.
 }
 std::cout<<"],\"histogram\":[";
 first=true;
 for(int j=0;j<=cap;++j){if(merged[j]){if(!first)std::cout<<",";first=false;std::cout<<"["<<j<<","<<merged[j]<<"]";}}
 std::cout<<"]}\n";
}
