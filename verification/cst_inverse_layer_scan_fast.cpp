#include <cstdint>
#include <iostream>
#include <vector>
#include <chrono>
using u64=std::uint64_t;using u128=unsigned __int128;
struct Big{
 std::vector<u64>a;
 explicit Big(size_t reserve=200000){a.reserve(reserve);a.push_back(0);}
 void trim(){while(a.size()>1&&!a.back())a.pop_back();}
 void mul3(){u64 carry=0;for(auto &v:a){u128 z=(u128)v*3+carry;v=(u64)z;carry=(u64)(z>>64);}if(carry)a.push_back(carry);}
 void addpow2(int e){size_t j=e/64;u64 bit=u64(1)<<(e%64);if(j>=a.size())a.resize(j+1,0);u128 z=(u128)a[j]+bit;a[j]=(u64)z;u64 carry=(u64)(z>>64);for(size_t i=j+1;carry;++i){if(i>=a.size())a.push_back(0);z=(u128)a[i]+carry;a[i]=(u64)z;carry=(u64)(z>>64);}}
 int bits()const{for(int i=(int)a.size()-1;i>=0;--i)if(a[i])return i*64+(63-__builtin_clzll(a[i]))+1;return 0;}
};
// Compare q + B*p3 against B*2^k without constructing either large power or D.
// This is exactly the comparison q >= B(2^k-p3).  The return convention is
// sign((q+B*p3) - B*2^k).
int cmp_roof(const Big&q,const Big&p3,u64 B,int k,std::vector<u64>&scratch){
 size_t n=q.a.size()>p3.a.size()?q.a.size():p3.a.size();
 size_t need=n+4;
 if(scratch.size()<need)scratch.resize(need,0);
 for(size_t i=0;i<need;++i)scratch[i]=0;
 u64 carry=0;
 for(size_t i=0;i<n;++i){
  u64 pv=i<p3.a.size()?p3.a[i]:0;
  u128 z=(u128)pv*B+carry+(i<q.a.size()?q.a[i]:0);
  scratch[i]=(u64)z;
  carry=(u64)(z>>64);
 }
 size_t pos=n;
 if(carry)scratch[pos++]=carry;
 while(pos>0&&!scratch[pos-1])--pos;
 // B*2^k is zero outside one or two limbs beginning at j=k/64.
 size_t j=k/64;int sh=k%64;
 u64 t0=(u64)(B<<sh),t1=sh?(u64)(B>>(64-sh)):0;
 size_t top=j+(t1?1:0);
 if(pos<top+1)return -1;
 if(pos>top+1)return 1;
 for(size_t ii=pos;ii-- >0;){
  u64 bv=0;
  if(ii==j)bv=t0;
  else if(ii==j+1)bv=t1;
  u64 av=scratch[ii];
  if(av<bv)return -1;if(av>bv)return 1;
 }
 return 0;
}
int main(int argc,char**argv){
 auto st=std::chrono::steady_clock::now();
 u64 B=argc>1?std::stoull(argv[1]):100000000000ULL;int stop=argc>2?std::stoi(argv[2]):190537;
 Big q,p3;p3.a[0]=1;
 std::vector<u64>scratch;scratch.reserve(400000);
 long long firstw=-1,firstlen=0;int firstcmp=0;
 for(int d=1;d<=stop;++d){
  q.mul3();q.addpow2(p3.bits()-1);
  p3.mul3();int k=p3.bits();
  int cmp=cmp_roof(q,p3,B,k,scratch);
  if(cmp>=0){firstw=d;firstlen=k;firstcmp=-cmp;break;} // report sign(BD-q), matching the original scanner
 }
 auto en=std::chrono::steady_clock::now();
 std::cout<<"{\"radius\":"<<B<<",\"weight_stop\":"<<stop<<",\"first_weight\":"<<firstw<<",\"length\":"<<firstlen<<",\"compare_sign\":"<<firstcmp<<",\"seconds\":"<<std::chrono::duration<double>(en-st).count()<<"}\n";
}
