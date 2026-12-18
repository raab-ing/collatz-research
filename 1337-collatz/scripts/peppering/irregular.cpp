// Build one nonperiodic positive Collatz prefix from a uniformly sampled composition.
#include <gmpxx.h>
#include <algorithm>
#include <cstdint>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <iterator>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>
#include "prefix.hpp"
struct Random {
    U x;
    U next(){
        x+=0x9e3779b97f4a7c15ULL;U y=x;
        y=(y^(y>>30))*0xbf58476d1ce4e5b9ULL;y=(y^(y>>27))*0x94d049bb133111ebULL;
        return y^(y>>31);
    }
    U below(U n){U cutoff=U(-n)%n;U y=next();while(y<cutoff)y=next();return y%n;}
};
int main(int argc,char**argv){
    if(argc!=6)return 2;
    U t=std::stoull(argv[1]),H=std::stoull(argv[2]),e=std::stoull(argv[3]),seed=std::stoull(argv[4]);
    std::string root=argv[5];
    if(t==0 || t>=H || e<2*H+100 || !nonnegative(t,H))return 3;
    Random gen{seed};
    std::vector<unsigned char>w;w.reserve(t);
    U remain=t-1,last=0,minpos=0,h=0;I minscore=0;
    for(U j=1;j<=H;++j){
        if(j<H && (!remain || gen.below(H-j)>=remain))continue;
        U v=j-last;if(v>255 || !v)return 4;
        w.push_back(v);last=j;if(j<H)--remain;
        I s=I(w.size())*log_lo-I(j)*scale;
        if(j<H && s<minscore){minscore=s;minpos=w.size();}
    }
    if(w.size()!=t || remain)return 4;
    std::rotate(w.begin(),w.begin()+minpos,w.end());
    U best_i=0,best_h=0,records=0,count5=0,run=0,maxrun=0;bool dipped=false;
    for(U j=0;j<t;++j){
        U i=j+1,v=w[j];h+=v;run=(v==1?run+1:0);maxrun=std::max(maxrun,run);count5+=(v>=5);
        if(!nonnegative(i,h))throw std::runtime_error("failed prefix nonnegativity");
        if(nonnegative(i-best_i,long(h-best_h))){
            if(dipped)++records;
            best_i=i;best_h=h;dipped=false;
        }else if(!dipped && !nonnegative(i-best_i,long(h-best_h)-2))dipped=true;
    }
    if(h!=H)return 5;
    std::ofstream wordfile(root+"/word.bin",std::ios::binary);
    wordfile.write(reinterpret_cast<const char*>(w.data()),w.size());wordfile.close();
    if(!wordfile)return 5;
    Compose compose(w);
    auto a=compose.range(0,t);if(a.h!=H)return 6;
    mpz_class p=power3(t),mod=mpz_class(1)<<(H+1),inv;
    if(!mpz_invert(inv.get_mpz_t(),p.get_mpz_t(),mod.get_mpz_t()))return 7;
    mpz_class lo=((mpz_class(1)<<H)-a.A)*inv%mod;if(lo<0)lo+=mod;
    std::vector<unsigned char>raw(std::istreambuf_iterator<char>(std::cin),{});
    mpz_class high;mpz_import(high.get_mpz_t(),raw.size(),1,1,1,0,raw.data());
    mpz_class start=(high<<(H+1))+lo;
    if(mpz_sizeinbase(start.get_mpz_t(),2)!=e+1)return 8;
    mpz_class y=p*start+a.A;
    if(mpz_scan1(y.get_mpz_t(),0)!=H)return 9;
    y>>=H;
    if(y<=start)return 10;
    binary(root+"/start.bin",start);binary(root+"/release.bin",y);
    long es,ey;
    double ds=mpz_get_d_2exp(&es,start.get_mpz_t()),dy=mpz_get_d_2exp(&ey,y.get_mpz_t());
    unsigned elapsed=0,descent=0;
    for(unsigned i=0;i<32768 && !descent;++i){
        y=3*y+1;++elapsed;U v=mpz_scan1(y.get_mpz_t(),0);
        while(v--){y>>=1;++elapsed;if(y<start && !descent)descent=elapsed;}
    }
    long double maxlog=(static_cast<long double>(I(best_i)*log_lo-I(best_h)*scale))/static_cast<long double>(scale);
    std::cout<<std::setprecision(16)<<std::ldexp(dy/ds,ey-es)<<" "<<descent<<" "<<records<<" "<<count5
             <<" "<<maxrun<<" "<<maxlog<<" "<<best_i<<" "<<best_h<<" "<<minpos<<"\n";
}
