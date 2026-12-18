#include <atomic>
#include <cstdint>
#include <iostream>
#include <mutex>
#include <string>
#include <thread>
#include <vector>
#include <algorithm>
using u64=unsigned long long;using u128=unsigned __int128;using i64=long long;

struct Prefix{int t,w;u64 bits;};
struct Stats{
 u64 words=0,negwords=0,negrots=0,neginitial=0;i64 minmargin=(1LL<<62);int maxrun=0;
 std::vector<std::string> examples;
};

static inline u64 modinv_pow2(u64 a,int k){
 u64 inv=a;
 for(int i=0;i<6;++i)inv*=2-a*inv;
 return inv;
}
static inline std::string bitstr(u64 bits,int k){
 std::string s;for(int i=0;i<k;++i)s.push_back((bits>>(k-1-i))&1?'1':'0');return s;
}
static void process_word(u64 bits,int k,int w,const std::vector<u64>&p3,Stats&st){
 ++st.words;
 u64 q=0;int seen=0;
 for(int i=0;i<k;++i){
  if((bits>>(k-1-i))&1){q+=p3[w-1-seen]*(1ULL<<i);++seen;}
 }
 int kshift=(k==64?0:k);
 u64 mod=(k==64?0:(1ULL<<k));
 u64 mask=(k==64?~0ULL:((1ULL<<k)-1));
 u64 p3w=p3[w];
 u64 inv=modinv_pow2(p3w&mask,k);
 u64 D=(1ULL<<k)-p3w;
 bool any=false;int negcount=0,minrunstart=-1;i64 minz=0;
 std::vector<int> negpos;negpos.reserve(k);
 for(int t=0;t<k;++t){
  u64 x=((-(u128)inv*q)&mask);
  if(x==0)x=(1ULL<<k);
  u64 y=(u64)(((u128)p3w*x+q)>>kshift);
  i64 z=(i64)x-(i64)y;
  if(z<0){any=true;++negcount;negpos.push_back(t);if(z<minz)minz=z;if(t==0)++st.neginitial;}
  if(z<st.minmargin)st.minmargin=z;
  if(t+1<k){
   bool bit=(bits>>(k-1-t))&1;
   if(bit)q=(3*q+D)/2;else q/=2;
  }
 }
 if(any){
  ++st.negwords;st.negrots+=negcount;
  // Circular maximum negative run.
  std::vector<bool> neg(k,false);for(int p:negpos)neg[p]=true;
  int best=0;
  for(int p:negpos){
   if(neg[(p-1+k)%k])continue;
   int len=0,j=p;while(neg[j%k]&&len<k){++len;++j;}
   best=std::max(best,len);
  }
  if(best>st.maxrun)st.maxrun=best;
  if(st.examples.size()<8)st.examples.push_back(bitstr(bits,k));
 }
}
static void dfs_rec(int t,int w,u64 bits,int k,int split,const std::vector<u64>&p3,std::vector<Prefix>&out){
 if(t==split){out.push_back({t,w,bits});return;}
 for(int bit=1;bit>=0;--bit){
  int nw=w+bit,nt=t+1;
  if(nt==k||p3[nw]>=(1ULL<<nt))dfs_rec(nt,nw,bits|(u64(bit)<<(k-1-t)),k,split,p3,out);
 }
}
static void dfs_suffix(int t,int w,u64 bits,int k,const std::vector<u64>&p3,Stats&st){
 if(t==k){
  if(p3[w]<(1ULL<<k))process_word(bits,k,w,p3,st);
  return;
 }
 for(int bit=1;bit>=0;--bit){
  int nw=w+bit,nt=t+1;
  if(nt==k||p3[nw]>=(1ULL<<nt))dfs_suffix(nt,nw,bits|(u64(bit)<<(k-1-t)),k,p3,st);
 }
}
int main(int argc,char**argv){
 int k=argc>1?std::stoi(argv[1]):27;
 int nthreads=argc>2?std::stoi(argv[2]):32;
 if(k>=63){std::cerr<<"this implementation expects k<63\n";return 2;}
 std::vector<u64>p3(k+1);p3[0]=1;for(int i=1;i<=k;++i)p3[i]=p3[i-1]*3;
 int split=std::min(k,14);
 std::vector<Prefix> prefixes;dfs_rec(0,0,0,k,split,p3,prefixes);
 std::atomic<size_t> next{0};
 std::vector<Stats> local(nthreads);
 std::vector<std::thread> threads;
 for(int ti=0;ti<nthreads;++ti){
  threads.emplace_back([&,ti]{
   for(;;){
    size_t idx=next.fetch_add(1);
    if(idx>=prefixes.size())break;
    Prefix p=prefixes[idx];
    dfs_suffix(p.t,p.w,p.bits,k,p3,local[ti]);
   }
  });
 }
 for(auto&th:threads)th.join();
 Stats all;
 for(auto&s:local){
  all.words+=s.words;all.negwords+=s.negwords;all.negrots+=s.negrots;all.neginitial+=s.neginitial;
  all.minmargin=std::min(all.minmargin,s.minmargin);all.maxrun=std::max(all.maxrun,s.maxrun);
  for(auto&e:s.examples)if(all.examples.size()<8)all.examples.push_back(e);
 }
 std::cout<<"{\"length\":"<<k<<",\"word_count\":"<<all.words<<",\"words_with_negative_rotations\":"<<all.negwords
  <<",\"negative_rotation_total\":"<<all.negrots<<",\"negative_initial_words\":"<<all.neginitial
  <<",\"max_negative_run\":"<<all.maxrun<<",\"minimum_margin\":"<<(all.words?all.minmargin:0)
  <<",\"prefixes\":"<<prefixes.size()<<",\"examples\":[";
 for(size_t i=0;i<all.examples.size();++i){if(i)std::cout<<',';std::cout<<'\"'<<all.examples[i]<<'\"';}
 std::cout<<"]}\n";
}
