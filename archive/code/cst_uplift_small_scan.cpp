#include <iostream>
#include <vector>
#include <cstdint>
#include <boost/multiprecision/cpp_int.hpp>
using boost::multiprecision::cpp_int;

int main(int argc,char**argv){
 if(argc!=4){std::cerr<<"usage: uplift_small_scan L W LIMIT\n";return 2;}
 int L=std::atoi(argv[1]),W=std::atoi(argv[2]);uint64_t limit=std::stoull(argv[3]);
 std::vector<cpp_int>p3(W+2);p3[0]=1;for(int i=1;i<=W+1;i++)p3[i]=p3[i-1]*3;
 cpp_int top=cpp_int(1)<<(L+1),mid=cpp_int(1)<<L;
 if(!(mid<p3[W]&&p3[W]<top)){std::cerr<<"not an overcritical scale\n";return 2;}
 uint64_t hits=0,first=0;cpp_int firstv=0;
 for(uint64_t seed=1;seed<=limit;seed+=2){
  cpp_int v=seed;int wt=0;bool ok=true;
  for(int t=0;t<L;t++){
   bool bit=(v&1)!=0;wt+=bit;int pl=t+1;
   if(wt>W||wt+(L-pl)<W){ok=false;break;}
   if(pl<L&&wt>=0&&!(p3[wt]>(cpp_int(1)<<pl))){ok=false;break;}
   v=bit?(3*v+1)/2:v/2;
  }
  if(ok&&wt==W){hits++;if(!first){first=seed;firstv=v;}}
 }
 std::cout<<"L "<<L<<" W "<<W<<" limit "<<limit<<" hits "<<hits;
 if(first)std::cout<<" first "<<first<<" endpoint "<<firstv;
 std::cout<<"\n";
}
