#include <cstdint>
#include <iostream>
#include <fstream>
#include <vector>
#include <string>
#include <omp.h>
using u64=std::uint64_t;using u128=unsigned __int128;
constexpr int LIMBS=32;
struct Big{
 u64 a[LIMBS]={};
 bool bit0()const{return a[0]&1;}
 void shift1(){for(int i=0;i<LIMBS-1;++i)a[i]=(a[i]>>1)|(a[i+1]<<63);a[LIMBS-1]>>=1;}
 static Big half3xp1(const Big&x){Big z;u64 carry=1;for(int i=0;i<LIMBS;++i){u128 v=(u128)x.a[i]*3+carry;z.a[i]=(u64)v;carry=(u64)(v>>64);}z.shift1();return z;}
 static Big triple(const Big&x){Big z;u64 carry=0;for(int i=0;i<LIMBS;++i){u128 v=(u128)x.a[i]*3+carry;z.a[i]=(u64)v;carry=(u64)(v>>64);}return z;}
 int cmp(const Big&o)const{for(int i=LIMBS-1;i>=0;--i){if(a[i]<o.a[i])return -1;if(a[i]>o.a[i])return 1;}return 0;}
 static Big power2(int t){Big z;z.a[t/64]=u64(1)<<(t%64);return z;}
};
// Exactness of the sieve: the first m parity bits depend only on the seed
// modulo 2^m.  Indeed, adding t2^m changes the state after j<m steps by
// t3^{w_j}2^{m-j}, so the next parity is unchanged.  For m<=32 the exact
// small simulation cannot overflow 64 bits: even an all-odd orbit grows by at
// most about 32+32 log_2(3/2)<52 bits.  Unset residues are a sound rejection
// filter; surviving residues are simply re-scanned exactly with wide integers.
static inline bool small_positive(int bits,u64 x,const std::vector<u64>&p3,int m){
 int w=0;
 for(int t=1;t<=m;++t){
  bool bit=x&1;w+=bit;
  if(w<64 && p3[w]<(u64(1)<<t))return false;
  x=bit?(3*x+1)>>1:x>>1;
 }
 return true;
}
int main(int argc,char**argv){
 if(argc<4){std::cerr<<"usage: seed_bound cap sieve_m [cache]\n";return 2;}
 long long bound=std::stoll(argv[1]);int cap=std::stoi(argv[2]);int m=std::stoi(argv[3]);
 if(m<8||m>32||cap>1200){std::cerr<<"unsupported parameters\n";return 2;}
 size_t oddbits=size_t(1)<<(m-1),words=(oddbits+63)/64;std::vector<u64> sieve(words,0);
 std::string cache=argc>4?argv[4]:"";
 bool loaded=false;
 if(!cache.empty()){
  FILE* in=fopen(cache.c_str(),"rb");
  if(in){loaded=fread(sieve.data(),8,words,in)==words;fclose(in);}
 }
 if(!loaded){
  std::vector<u64> p3small(65);p3small[0]=1;for(int i=1;i<65;++i)p3small[i]=p3small[i-1]*3;
  #pragma omp parallel for schedule(static)
  for(long long idx=0;idx<(long long)oddbits;++idx){
   u64 r=(u64)(2*idx+1);
   if(small_positive(m,r,p3small,m)){
    u64 mask=u64(1)<<(idx&63);
    __atomic_fetch_or(&sieve[idx>>6],mask,__ATOMIC_RELAXED);
   }
  }
  if(!cache.empty()){FILE* out=fopen(cache.c_str(),"wb");if(out){fwrite(sieve.data(),8,words,out);fclose(out);}}
 }
 std::vector<Big> p3(cap+2);p3[0].a[0]=1;for(int i=1;i<cap+2;++i)p3[i]=Big::triple(p3[i-1]);
 std::vector<Big> p2(cap+1);for(int t=0;t<=cap;++t)p2[t]=Big::power2(t);
 int nt=omp_get_max_threads();std::vector<int> bestlen(nt,0);std::vector<long long> bestseed(nt,0);std::vector<long long> tested(nt,0);
 u64 maskmod=(u64(1)<<m)-1;
 #pragma omp parallel for schedule(static)
 for(long long seed=1;seed<bound;seed+=2){
  int id=omp_get_thread_num();u64 idx=(seed&maskmod)>>1;
  if(!(sieve[idx>>6]&(u64(1)<<(idx&63))))continue;
  tested[id]++;
  // The residue survived the first m steps.  Recompute them in native u64;
  // for seed bounds used here this cannot overflow (about 59 bits at m=32).
  u64 small=(u64)seed;int weight=0;
  for(int t=1;t<=m;++t){bool bit=small&1;weight+=bit;small=bit?(3*small+1)>>1:small>>1;}
  Big value;value.a[0]=small;int positive=cap;
  for(int t=m+1;t<=cap;++t){
   bool bit=value.bit0();weight+=bit;
   if(p3[weight].cmp(p2[t])<0){positive=t-1;break;}
   if(bit)value=Big::half3xp1(value);else value.shift1();
  }
  if(positive>bestlen[id]){bestlen[id]=positive;bestseed[id]=seed;}
 }
 int best=0;long long arg=0,testedtotal=0;for(int i=0;i<nt;++i){if(bestlen[i]>best){best=bestlen[i];arg=bestseed[i];}testedtotal+=tested[i];}
 std::cout<<"{\"seed_bound\":"<<bound<<",\"cap\":"<<cap<<",\"sieve_m\":"<<m<<",\"tested_after_sieve\":"<<testedtotal<<",\"max_positive_prefix_length\":"<<best<<",\"argmax_seed\":"<<arg<<"}\n";
}
