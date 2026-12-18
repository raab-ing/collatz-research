#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

using u64 = std::uint64_t;
using u128 = __uint128_t;

static int target_n, sig, max_weight;
static u64 modulus, power3n, gap, inv2powk;
static std::vector<int> kappas, current_positions, best_positions;
static u64 count_nodes=0, cert_failures=0;
static long double min_ratio_all=1.0e100L, min_ratio_floor3=1.0e100L, min_ratio_floor10=1.0e100L;
static u64 best_Y=0,best_floor=0,best_S=0;
static long double best_ratio=-1;

static u64 mulmod(u64 a,u64 b,u64 m){return (u64)(((u128)a*b)%m);}
static u64 powmod(u64 a,u64 e,u64 m){u64 r=1%m;while(e){if(e&1)r=mulmod(r,a,m);a=mulmod(a,a,m);e>>=1;}return r;}

static inline void process_node(u64 S){
  ++count_nodes;
  u64 Y=mulmod(S%power3n,inv2powk,power3n);
  if(Y==0)Y=power3n;
  bool cert=(u128)gap*Y>(u128)S;
  if(!cert)++cert_failures;
  u64 floorq=S/gap;
  long double ratio=floorq?(long double)Y/(long double)floorq:1.0e100L;
  if(ratio<min_ratio_all)min_ratio_all=ratio;
  if(floorq>=3&&ratio<min_ratio_floor3)min_ratio_floor3=ratio;
  if(floorq>=10&&ratio<min_ratio_floor10)min_ratio_floor10=ratio;
  if(best_ratio<0||ratio<best_ratio){
    best_ratio=ratio;best_Y=Y;best_floor=floorq;best_S=S;
    best_positions.assign(current_positions.begin(),current_positions.begin()+target_n+1);
  }
}

static void dfs(int weight,int last,u64 S){
  if(weight==target_n){process_node(S);return;}
  int upper=kappas[weight+1];
  for(int j=last+1;j<=upper;++j){
    current_positions[weight+1]=j;
    dfs(weight+1,j,3*S+(1ULL<<j));
  }
}

int main(int argc,char**argv){
  if(argc!=2){std::cerr<<"usage: cst_semigroup_fast N\n";return 2;}
  target_n=std::atoi(argv[1]);
  if(target_n<1||target_n>30){std::cerr<<"N must be in [1,30]\n";return 2;}
  max_weight=target_n+1;
  kappas.assign(max_weight+2,0);
  std::vector<u64> pow3(max_weight+2,1);
  for(int i=1;i<=max_weight+1;++i)pow3[i]=pow3[i-1]*3;
  for(int i=1;i<=max_weight+1;++i){
    int k=(int)(i*1.5849625007211562L)+2;
    while((u128(1)<<k)>=(u128)pow3[i])--k;
    while((u128(1)<<(k+1))<(u128)pow3[i])++k;
    kappas[i]=k;
  }
  sig=kappas[target_n+1]+1;
  modulus=1ULL<<sig;
  power3n=pow3[target_n+1];
  gap=modulus-power3n;
  u64 inv2=(power3n+1)/2;
  inv2powk=powmod(inv2,sig,power3n);
  current_positions.assign(target_n+1,0);
  auto started=std::chrono::steady_clock::now();
  if(target_n>=1)current_positions[1]=1;
  if(target_n==1)process_node(5);else dfs(1,1,5);
  double elapsed=std::chrono::duration<double>(std::chrono::steady_clock::now()-started).count();
  std::cout<<"{\"n\":"<<target_n<<",\"length\":"<<sig<<",\"count\":"<<count_nodes
    <<",\"certificate_failures\":"<<cert_failures
    <<",\"min_ratio_all\":"<<(double)min_ratio_all
    <<",\"min_ratio_floor3\":"<<(double)min_ratio_floor3
    <<",\"min_ratio_floor10\":"<<(double)min_ratio_floor10
    <<",\"riskiest\":{\"Y\":"<<best_Y<<",\"floor\":"<<best_floor<<",\"ratio\":"<<(double)best_ratio<<",\"positions\":[";
  for(size_t i=0;i<best_positions.size();++i){if(i)std::cout<<",";std::cout<<best_positions[i];}
  std::cout<<"]},\"seconds\":"<<elapsed<<"}\n";
}
