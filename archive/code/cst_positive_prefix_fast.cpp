#include <cstdint>
#include <iostream>
#include <vector>
#include <omp.h>
using u64=std::uint64_t;using u128=unsigned __int128;
constexpr int LIMBS=32; // 2048 bits
struct Big{
 u64 a[LIMBS]={};
 bool bit0()const{return a[0]&1;}
 void shift1(){for(int i=0;i<LIMBS-1;++i)a[i]=(a[i]>>1)|(a[i+1]<<63);a[LIMBS-1]>>=1;}
 static Big half3xp1(const Big&x){
  Big z;u64 carry=1;
  for(int i=0;i<LIMBS;++i){
   u128 v=(u128)x.a[i]*3+carry;
   z.a[i]=(u64)v;carry=(u64)(v>>64);
  }
  z.shift1();return z;
 }
 static Big triple(const Big&x){
  Big z;u64 carry=0;
  for(int i=0;i<LIMBS;++i){u128 v=(u128)x.a[i]*3+carry;z.a[i]=(u64)v;carry=(u64)(v>>64);}
  return z;
 }
 int cmp(const Big&o)const{
  for(int i=LIMBS-1;i>=0;--i){if(a[i]<o.a[i])return -1;if(a[i]>o.a[i])return 1;}
  return 0;
 }
 static Big power2(int t){Big z;z.a[t/64]=u64(1)<<(t%64);return z;}
};
int main(int argc,char**argv){
 if(argc<3){std::cerr<<"usage: seed_bound cap\n";return 2;}
 long long bound=std::stoll(argv[1]);int cap=std::stoi(argv[2]);
 if(cap>1200){std::cerr<<"cap above 1200 needs larger fixed limbs\n";return 2;}
 std::vector<Big> p3(cap+2);p3[0].a[0]=1;for(int i=1;i<cap+2;++i)p3[i]=Big::triple(p3[i-1]);
 std::vector<Big> p2(cap+1);for(int t=0;t<=cap;++t)p2[t]=Big::power2(t);
 int nt=omp_get_max_threads();std::vector<int> bestlen(nt,0);std::vector<long long> bestseed(nt,0);std::vector<std::vector<int>> hist(nt,std::vector<int>(cap+1));
 #pragma omp parallel for schedule(static)
 for(long long seed=1;seed<bound;seed+=2){
  int id=omp_get_thread_num();Big value;value.a[0]=(u64)seed;
  int weight=0,positive=cap;
  for(int t=1;t<=cap;++t){
   bool bit=value.bit0();weight+=bit;
   if(p3[weight].cmp(p2[t])<0){positive=t-1;break;}
   if(bit)value=Big::half3xp1(value);else value.shift1();
  }
  hist[id][positive]++;
  if(positive>bestlen[id]){bestlen[id]=positive;bestseed[id]=seed;}
 }
 int best=0;long long arg=0;std::vector<int> h(cap+1);
 for(int i=0;i<nt;++i){if(bestlen[i]>best){best=bestlen[i];arg=bestseed[i];}for(int j=0;j<=cap;++j)h[j]+=hist[i][j];}
 std::cout<<"{\"seed_bound\":"<<bound<<",\"cap\":"<<cap<<",\"max_positive_prefix_length\":"<<best<<",\"argmax_seed\":"<<arg<<",\"histogram\":[";
 bool first=true;for(int j=0;j<=cap;++j)if(h[j]){if(!first)std::cout<<",";first=false;std::cout<<"["<<j<<","<<h[j]<<"]";}
 std::cout<<"]}\n";
}
