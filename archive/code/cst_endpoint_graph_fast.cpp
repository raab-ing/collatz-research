#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <vector>
#include <string>
#include <omp.h>
using u64=std::uint64_t;using u128=__uint128_t;
struct Node{u64 mask=0,x=0,y=0,margin=0;int len=0;};
struct Edge{int suffix=0,parent=0,cut=0;u64 uplift=0;};
static u64 modinv_pow2(u64 a){u64 x=1;for(int i=0;i<6;++i)x*=2-a*x;return x;}
static std::string bits_string(u64 mask,int len){std::string s;for(int i=0;i<len;++i)s.push_back('0'+((mask>>i)&1));return s;}
static inline bool positive(int t,int w){
 static u64 p3[64];static bool init=false;
 if(!init){p3[0]=1;for(int i=1;i<64;++i)p3[i]=p3[i-1]*3;init=true;}
 return p3[w]>=(1ULL<<t);
}
struct GenLocal{std::vector<Node>nodes;u64 count=0;};
static void dfs_gen(int L,int W,int t,int w,u64 mask,u128 q,GenLocal&lo){
 if(t==L){
  if(w!=W)return;
  u64 mod=1ULL<<L,p3=1;for(int i=0;i<W;++i)p3*=3;
  u64 qm=(u64)(q&(mod-1));
  u64 x=(u64)(((u128)(mod-qm)*modinv_pow2(p3))&(mod-1));if(!x)x=mod;
  u128 num=(u128)p3*x+q;
  if(num%mod)return; // should never happen
  u64 y=(u64)(num/mod);
  if(y<x)lo.nodes.push_back({mask,x,y,x-y,L});
  ++lo.count;return;
 }
 int rem=L-t;
 if(w>W||W-w>rem)return;
 for(int bit=1;bit>=0;--bit){
  int nt=t+1,nw=w+bit;
  if(nt==L||positive(nt,nw)){
   dfs_gen(L,W,nt,nw,mask|(u64(bit)<<t),bit?3*q+(u128(1)<<t):q,lo);
  }
 }
}
int weight_for_length(int L){
 for(int d=0;d<=L;++d){
  u64 p=1;for(int i=0;i<d;++i)p*=3;
  if(p>=(1ULL<<(L-1))&&p<(1ULL<<L))return d;
  if(p>=(1ULL<<L))break;
 }
 return -1;
}
int main(){
 const int MAXL=31;
 std::vector<int> lengths={5,7,10,12,13,15,16,18,20,21,23,24,26,27,29,31};
 std::vector<Node>nodes;std::vector<std::pair<int,int>> counts;
 auto st=std::chrono::steady_clock::now();
 for(int L:lengths){
  int W=weight_for_length(L);
  std::vector<GenLocal>locals(omp_get_max_threads());
  // Parallelize by first five bits; recursion overhead is modest at these lengths.
  int split=std::min(5,L-1);
  std::vector<std::pair<u64,int>> starts;
  for(int mask=0;mask<(1<<split);++mask){
   int w=0;bool ok=true;
   for(int i=0;i<split;++i){w+=(mask>>i)&1;if(!positive(i+1,w)){ok=false;break;}}
   if(ok&&w<=W)starts.push_back({mask,w});
  }
  #pragma omp parallel for schedule(dynamic)
  for(int si=0;si<(int)starts.size();++si){
   int id=omp_get_thread_num();u64 mask=starts[si].first;int w=starts[si].second;
   // Recompute q for the fixed prefix.
   u128 q=0;int weight=0;
   for(int i=0;i<split;++i)if((mask>>i)&1){++weight;q=3*q+(u128(1)<<i);}
   dfs_gen(L,W,split,weight,mask,q,locals[id]);
  }
  int before=nodes.size();
  for(auto &lo:locals)nodes.insert(nodes.end(),lo.nodes.begin(),lo.nodes.end());
  counts.push_back({L,(int)nodes.size()-before});
 }
 std::unordered_map<u64,int> index;index.reserve(nodes.size()*2);
 for(int i=0;i<(int)nodes.size();++i)index[(nodes[i].mask<<6)|nodes[i].len]=i;
 std::vector<Edge> edges;
 for(int i=0;i<(int)nodes.size();++i){
  const Node&nd=nodes[i];
  // states[cut] after cut bits; simulate once.
  u128 v=nd.x;
  std::vector<u64> state(nd.len+1);state[0]=nd.x;
  for(int pos=0;pos<nd.len;++pos){
   if((nd.mask>>pos)&1)v=(3*v+1)/2;else v/=2;
   state[pos+1]=(u64)v;
  }
  for(int cut=1;cut<nd.len-1;++cut){
   int sl=nd.len-cut;
   if(sl<5)continue; // suffix lattice lengths start at 5
   u64 sm=nd.mask>>cut;
   auto it=index.find((sm<<6)|sl);
   if(it!=index.end()&&state[cut]==nodes[it->second].x){
    edges.push_back({it->second,i,cut,nd.mask&((1ULL<<cut)-1)});
   }
  }
 }
 int endpoint_bad=0,margin_bad=0;
 for(auto&e:edges){
  if(nodes[e.parent].y!=nodes[e.suffix].y)++endpoint_bad;
  if(nodes[e.parent].margin>=nodes[e.suffix].margin)++margin_bad;
 }
 auto compute=[&](bool nontrivial){
  std::vector<int>depth(nodes.size(),1),bestedge(nodes.size(),-1);
  std::vector<int>order(nodes.size());for(int i=0;i<(int)order.size();++i)order[i]=i;
  std::sort(order.begin(),order.end(),[&](int a,int b){return nodes[a].len>nodes[b].len;});
  std::vector<std::vector<int>> bysuffix(nodes.size());
  for(int ei=0;ei<(int)edges.size();++ei)if(!nontrivial||!(edges[ei].cut==1&&edges[ei].uplift==1))bysuffix[edges[ei].suffix].push_back(ei);
  for(int idx:order){
   for(int ei:bysuffix[idx]){
    int p=edges[ei].parent;
    if(depth[p]+1>depth[idx]){depth[idx]=depth[p]+1;bestedge[idx]=ei;}
   }
  }
  int maxd=0;for(int d:depth)maxd=std::max(maxd,d);
  std::vector<int>mind(maxd+1,-1);
  for(int i=0;i<(int)nodes.size();++i){
   int d=depth[i];
   if(d>=2&&(mind[d]<0||nodes[i].margin<nodes[mind[d]].margin))mind[d]=i;
  }
  return std::make_tuple(depth,bestedge,mind,maxd);
 };
 auto [depth,bestedge,mind,maxd]=compute(false);
 auto [ndepth,nbestedge,nmind,nmaxd]=compute(true);
 auto print_row=[&](int d,int idx,std::vector<int>&be,std::vector<int>&dep,bool filtered){
  if(idx<0)return;
  std::cout<<"{\"depth\":"<<d<<",\"x\":"<<nodes[idx].x<<",\"y\":"<<nodes[idx].y<<",\"margin\":"<<nodes[idx].margin<<",\"word\":\""<<bits_string(nodes[idx].mask,nodes[idx].len)<<"\",\"uplifts\":[";
  bool first=true;int cur=idx;std::string chain="";int guard=0;
  while(be[cur]>=0&&guard<20){
   Edge&e=edges[be[cur]];if(!first)std::cout<<",";first=false;std::cout<<"\""<<bits_string(e.uplift,e.cut)<<"\"";cur=e.parent;++guard;
  }
  std::cout<<"]}";
 };
 std::cout<<"{\"max_length\":"<<MAXL<<",\"node_count\":"<<nodes.size()<<",\"edge_count\":"<<edges.size()<<",\"endpoint_mismatches\":"<<endpoint_bad<<",\"margin_nondecreasing\":"<<margin_bad<<",\"counts\":[";
 bool first=true;for(auto [L,c]:counts){if(!first)std::cout<<",";first=false;std::cout<<"{\"length\":"<<L<<",\"count\":"<<c<<"}";}
 std::cout<<"],\"depth_frontier\":[";
 first=true;for(int d=2;d<=maxd;++d)if(mind[d]>=0){if(!first)std::cout<<",";first=false;print_row(d,mind[d],bestedge,depth,false);}
 std::cout<<"],\"nontrivial_depth_frontier\":[";
 first=true;for(int d=2;d<=nmaxd;++d)if(nmind[d]>=0){if(!first)std::cout<<",";first=false;print_row(d,nmind[d],nbestedge,ndepth,true);}
 std::cout<<"],\"max_depth\":"<<maxd<<",\"nontrivial_max_depth\":"<<nmaxd<<",\"seconds\":"<<std::chrono::duration<double>(std::chrono::steady_clock::now()-st).count()<<"}\n";
}
