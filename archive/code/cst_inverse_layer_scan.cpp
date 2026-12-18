#include <cstdint>
#include <iostream>
#include <vector>
#include <chrono>
using u64=std::uint64_t;using u128=unsigned __int128;
struct Big{
 std::vector<u64>a;
 Big(size_t reserve=6000){a.reserve(reserve);a.push_back(0);}
 void trim(){while(a.size()>1&&!a.back())a.pop_back();}
 void mul3(){u64 carry=0;for(auto &v:a){u128 z=(u128)v*3+carry;v=(u64)z;carry=(u64)(z>>64);}if(carry)a.push_back(carry);}
 void addpow2(int e){size_t j=e/64;u64 bit=u64(1)<<(e%64);if(j>=a.size())a.resize(j+1,0);u128 z=(u128)a[j]+bit;a[j]=(u64)z;u64 carry=(u64)(z>>64);for(size_t i=j+1;carry;++i){if(i>=a.size())a.push_back(0);z=(u128)a[i]+carry;a[i]=(u64)z;carry=(u64)(z>>64);}}
 int bits()const{int n=(int)a.size()*64;for(int i=(int)a.size()-1;i>=0;--i)if(a[i])return i*64+(63-__builtin_clzll(a[i]))+1;return 0;}
};
int cmpmul(const Big&x,u64 m,const Big&y){ // compare x*m with y
 u64 carry=0;size_t n=x.a.size();
 for(size_t i=0;i<n||carry;++i){
  u64 xv=i<n?(u64)(((u128)x.a[i]*m+carry)):0;
  u128 z=i<n?(u128)x.a[i]*m+carry:carry;
  xv=(u64)z;carry=(u64)(z>>64);
  u64 yv=i<y.a.size()?y.a[i]:0;
  if(xv!=yv){
   // Must compare the most significant differing limb, so continue scanning.
  }
 }
 // Simpler exact comparison: construct no permanent product but scan high to low.
 std::vector<u64> p(x.a.size()+2,0);carry=0;
 for(size_t i=0;i<x.a.size();++i){u128 z=(u128)x.a[i]*m+carry;p[i]=(u64)z;carry=(u64)(z>>64);}if(carry)p[x.a.size()]=carry;
 size_t n2=p.size()>y.a.size()?p.size():y.a.size();
 for(size_t ii=n2;ii-- >0;){u64 av=ii<p.size()?p[ii]:0,bv=ii<y.a.size()?y.a[ii]:0;if(av<bv)return -1;if(av>bv)return 1;}
 return 0;
}
Big subtract_power2_minus(const Big&p3,int k){
 Big out;out.a.assign(k/64+2,0);out.a[k/64]=u64(1)<<(k%64);
 u64 borrow=0;
 for(size_t i=0;i<out.a.size();++i){
  u64 sub=i<p3.a.size()?p3.a[i]:0;
  u64 av=out.a[i], res=av-sub-borrow;
  bool nb=(borrow? av<=sub:av<sub);
  out.a[i]=res;borrow=nb;
 }
 out.trim();return out;
}
int main(int argc,char**argv){
 auto st=std::chrono::steady_clock::now();
 u64 B=argc>1?std::stoull(argv[1]):100000000000ULL;int stop=argc>2?std::stoi(argv[2]):190537;Big q,p3;p3.a[0]=1;
 long long firstw=-1,firstlen=0;int firstcmp=0;
 for(int d=1;d<=stop;++d){
  q.mul3();q.addpow2(p3.bits()-1);
  p3.mul3();int k=p3.bits();
  Big D=subtract_power2_minus(p3,k);
  int cmp=cmpmul(D,B,q); // compare B*D with q
  if(cmp<=0){firstw=d;firstlen=k;firstcmp=cmp;break;}
 }
 auto en=std::chrono::steady_clock::now();
 std::cout<<"{\"radius\":"<<B<<",\"weight_stop\":"<<stop<<",\"first_weight\":"<<firstw<<",\"length\":"<<firstlen<<",\"compare_sign\":"<<firstcmp<<",\"seconds\":"<<std::chrono::duration<double>(en-st).count()<<"}\n";
}
