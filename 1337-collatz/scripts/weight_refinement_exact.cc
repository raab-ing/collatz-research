#include <gmpxx.h>
#include <array>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

using Z=mpz_class;
std::array<Z,95> P;
struct State { Z x; int b,r; };

bool smaller(const Z& x,const Z& n,int a,int q,bool gate,bool last_odd){
    const Z limit=Z(1)<<a;
    std::vector<State> stack;
    if(!gate) stack.push_back({x,0,0});
    else {
        // This is an earliest-clock screen, not a prescribed-target search.
        if(x%3!=2)return false;
        if(last_odd) stack.push_back({x<<1,1,0});
        else {
            if(q==0)return false;
            stack.push_back({((x<<1)-1)/3,1,1});
        }
    }
    while(!stack.empty()){
        auto [w,b,r]=stack.back(); stack.pop_back();
        if(w<n && (P[q-r]<<b)<=limit)return true;
        int k=std::min(a-b,q-r);
        // All remaining odd inverses first is a lower bound in shifted coordinates.
        if((P[q-r-k]<<(b+k))>limit || ((w+1)<<k)>n*P[k])continue;
        if(r==q)continue;
        // Every useful reverse branch eventually uses an odd inverse.
        for(int e=0;e<a-b;++e){
            Z even=w<<e;
            if(even%3!=2)continue;
            stack.push_back({((even<<1)-1)/3,b+e+1,r+1});
        }
    }
    return false;
}

int main(int argc,char**argv){
    if(argc<2||argc>3)return 2;
    const std::string mode=argc==3 ? argv[2] : "";
    const bool gate=mode!="--ungated";
    const bool skip74=mode=="--certified-parent74" || mode=="--certified-parent78" || mode=="--certified-parent82" || mode=="--certified-parent86" || mode=="--certified-parent90";
    if(!mode.empty()&&gate&&!skip74)return 2;
    const int depth=std::stoi(argv[1]);
    if(depth<1||depth>94||(mode=="--certified-parent74"&&depth!=78)||(mode=="--certified-parent78"&&depth!=82)||(mode=="--certified-parent82"&&depth!=86)||(mode=="--certified-parent86"&&depth!=90)||(mode=="--certified-parent90"&&depth!=94))return 2;
    P[0]=1;for(int i=1;i<=94;++i)P[i]=3*P[i-1];
    Z u;
    const Z modulus=Z(1)<<depth;
    const Z floor=Z(1)<<71;
    while(std::cin>>u){
        if(u<1||u>=modulus||!mpz_odd_p(u.get_mpz_t()))return 2;
        Z offset;
        const Z relative=u-floor;
        mpz_fdiv_r(offset.get_mpz_t(),relative.get_mpz_t(),modulus.get_mpz_t());
        Z n=floor+offset,x=n;
        int q=0;
        bool found=false;
        for(int a=1;a<=depth;++a){
            bool odd=mpz_odd_p(x.get_mpz_t());
            if(odd){++q;x=3*x+1;}
            x>>=1;
            // Only use these modes for lifts of certified retained parents.
            if(skip74 && a<=depth-4)continue;
            if(x<n && P[q]<(Z(1)<<a)){
                std::cout<<"descent "<<a<<'\n';found=true;break;
            }
            if(smaller(x,n,a,q,gate,odd)){
                std::cout<<"merger "<<a<<'\n';found=true;break;
            }
        }
        if(!found)std::cout<<"none 0\n";
    }
    return std::cin.eof()?0:2;
}
