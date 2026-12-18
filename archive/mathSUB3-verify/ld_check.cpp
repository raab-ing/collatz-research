#include <bits/stdc++.h>
using namespace std;
int main(){
 ifstream in("data/memory-family-input-cert.txt");
 int maxLen,maxWeight; in>>maxLen>>maxWeight;
 vector<int> minw(maxLen+2); for(int &x:minw)in>>x;
 int nr;in>>nr; vector<pair<int,int>> records(nr);
 for(auto &p:records)in>>p.first>>p.second;
 vector<long double> cnt(maxWeight+2,0),ncnt(maxWeight+2,0);
 cnt[0]=1;
 vector<tuple<int,int,int,long double>> outs;
 map<int,vector<pair<int,int>>> targets;
 for(auto [k,d]:records)for(int s=3;s<=15;s++){int L=k-1-s;if(L>=1&&L<=maxLen)targets[L].push_back({k,s});}
 cout<<setprecision(21);
 for(int pos=0;pos<maxLen;pos++){
  int npos=pos+1,mw=minw[npos]; fill(ncnt.begin(),ncnt.end(),0.0L);
  int wupper=min(maxWeight,npos+1);
  for(int w=0;w<=wupper;w++){
   long double c=cnt[w]; if(c==0)continue;
   if(w>=mw)ncnt[w]+=c;
   int nw=w+1;
   if(nw<=maxWeight&&nw>=mw)ncnt[nw]+=c;
  }
  long double total=0;for(long double x:ncnt)total+=x;
  for(int w=0;w<=maxWeight;w++)cnt[w]=ncnt[w]/total;
  if(targets.count(npos)){
   for(auto [k,s]:targets[npos]){
    int d=-1;for(auto [kk,dd]:records)if(kk==k)d=dd;
    outs.push_back({k,s,npos,cnt[d-2]});
   }
  }
 }
 cerr<<"done\n";
 for(auto [k,s,npos,p]:outs)cout<<k<<","<<s<<","<<npos<<","<<p<<"\n";
}
