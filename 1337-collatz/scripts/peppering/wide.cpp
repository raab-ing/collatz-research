// Wide exact shortcut blocks for very large Collatz orbits.
#include <gmpxx.h>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <iterator>
#include <map>
#include <stdexcept>
#include <vector>
using U=std::uint64_t;
using V=__uint128_t;
struct Stats { unsigned odd,tail; };
struct Entry { unsigned factor,end,odd,tail; };
mpz_class pow3(unsigned e){mpz_class p;mpz_ui_pow_ui(p.get_mpz_t(),3,e);return p;}
class Advance {
    std::vector<Entry> table=std::vector<Entry>(1<<16);
    std::array<mpz_class,2049> small;
    std::map<unsigned,mpz_class> anchors;
    std::size_t cached_bytes=0;
    std::array<mpz_class,32> scratch;
    mpz_class weight,tmp,extra;
    void times_power(mpz_class& x,unsigned e) {
        if(e<=40){mpz_mul_ui(x.get_mpz_t(),x.get_mpz_t(),small[e].get_ui());return;}
        if(e<small.size()){x*=small[e];return;}
        unsigned bits=32-__builtin_clz(e);
        unsigned stride=1U<<(bits/2+2),rem=e%stride,base=e-rem;
        auto it=anchors.find(base);
        if(it==anchors.end() && cached_bytes < (1ULL<<29)){
            it=anchors.emplace(base,pow3(base)).first;cached_bytes+=mpz_size(it->second.get_mpz_t())*sizeof(mp_limb_t);
        }
        if(it==anchors.end()){weight=pow3(e);x*=weight;return;}
        if(!rem){x*=it->second;return;}
        if(rem<small.size())weight=it->second*small[rem];
        else { mpz_ui_pow_ui(tmp.get_mpz_t(),3,rem);weight=it->second*tmp; }
        x*=weight;
    }
    Stats leaf(mpz_class& x){
        V z=mpz_get_ui(x.get_mpz_t());
        unsigned a=0,tail=0;
        for(int i=0;i<4;++i){
            const auto& row=table[unsigned(z)&65535];
            z=(z>>16)*row.factor+row.end;
            a+=row.odd;tail=row.odd?row.tail:tail+16;
        }
        x>>=64;times_power(x,a);
        if(z>>64){
            std::array<U,2>b={U(z),U(z>>64)};
            mpz_import(extra.get_mpz_t(),2,-1,sizeof(U),0,0,b.data());x+=extra;
        }else x+=U(z);
        return {a,tail};
    }
public:
    Advance(){
        static_assert(sizeof(unsigned long)==8);
        small[0]=1;for(unsigned i=1;i<small.size();++i)small[i]=3*small[i-1];
        for(unsigned i=0;i<table.size();++i){
            unsigned x=i,a=0,tail=0;
            for(int j=0;j<16;++j){
                if(x&1){x=3*x+1;++a;tail=0;}
                x/=2;++tail;
            }
            table[i]={unsigned(small[a].get_ui()),x,a,tail};
        }
    }
    Stats go(mpz_class& x,unsigned w,unsigned level=0){
        if(w==64)return leaf(x);
        auto &r=scratch.at(level);
        mpz_fdiv_r_2exp(r.get_mpz_t(),x.get_mpz_t(),w);x>>=w;
        auto left=go(r,w/2,level+1);
        auto right=go(r,w/2,level+1);
        unsigned a=left.odd+right.odd;
        times_power(x,a);x+=r;
        return {a,right.odd?right.tail:left.tail+w/2};
    }
};
int main(int argc,char**argv){
    if(argc<2 || argc>5)return 2;
    unsigned width=std::stoul(argv[1]);if(width<64 || width>(1U<<28) || (width&(width-1)))return 2;
    std::string path=argc>=3?argv[2]:"";U target=argc>=4?std::stoull(argv[3]):0;
    std::vector<unsigned char>b(std::istreambuf_iterator<char>(std::cin),{});
    mpz_class x;mpz_import(x.get_mpz_t(),b.size(),1,1,1,0,b.data());if(x<1)return 2;
    std::vector<unsigned char>().swap(b);
    U cap=100*mpz_sizeinbase(x.get_mpz_t(),2)+10000,o=0,h=0,tail=0;
    if(!path.empty()){
        auto f=std::fopen((path+".state").c_str(),"rb");
        if(f){
            unsigned long long a,e,z,limit;
            if(std::fscanf(f,"%llu %llu %llu %llu",&a,&e,&z,&limit)!=4 || std::fgetc(f)!='\n' ||
               limit!=cap || !mpz_inp_raw(x.get_mpz_t(),f))return 3;
            std::fclose(f);o=a;h=e;tail=z;
        }
    }
    auto stamp=std::chrono::steady_clock::now(),last_save=stamp;
    Advance step;
    while(x!=1 && o+h<cap && (!target || h<target)){
        unsigned k=width;auto bits=mpz_sizeinbase(x.get_mpz_t(),2);
        while(k>=64 && (k+1>=bits || U(2)*k>cap-o-h || (target && k>target-h)))k/=2;
        if(k>=64){auto z=step.go(x,k);o+=z.odd;h+=k;tail=z.odd?z.tail:tail+k;}
        else if(mpz_odd_p(x.get_mpz_t())){x=3*x+1;++o;tail=0;}
        else{x>>=1;++h;++tail;}
        if(!path.empty()){
            auto now=std::chrono::steady_clock::now();
            if(now-stamp>=std::chrono::seconds(30)){
                std::ofstream f(path+".tmp");f<<o<<" "<<h<<" "<<mpz_sizeinbase(x.get_mpz_t(),2)<<"\n";f.close();
                if(!f || std::rename((path+".tmp").c_str(),path.c_str()))return 4;
                stamp=now;
            }
            if(now-last_save>=std::chrono::minutes(4)){
                auto f=std::fopen((path+".new").c_str(),"wb");if(!f)return 4;
                std::fprintf(f,"%llu %llu %llu %llu\n",(unsigned long long)o,(unsigned long long)h,(unsigned long long)tail,(unsigned long long)cap);
                if(!mpz_out_raw(f,x.get_mpz_t()) || std::fclose(f) || std::rename((path+".new").c_str(),(path+".state").c_str()))return 4;
                last_save=now;
            }
        }
    }
    if(target && h==target){
        std::cout<<"benchmark "<<o<<" "<<h<<" "<<tail<<" "<<mpz_sizeinbase(x.get_mpz_t(),2)<<" "
                 <<mpz_fdiv_ui(x.get_mpz_t(),18446744073709551557UL)<<" "<<mpz_fdiv_ui(x.get_mpz_t(),18446744073709551533UL)<<"\n";
        if(argc>=5){auto f=std::fopen(argv[4],"wb");if(!f || !mpz_out_raw(f,x.get_mpz_t()) || std::fclose(f))return 4;}
    }else std::cout<<(x==1?"reached_one":"step_limit")<<" "<<o<<" "<<h<<" "<<tail<<" "<<cap<<" "<<x.get_str(16)<<"\n";
}
