#pragma once
#include <gmpxx.h>
#include <cstdint>
#include <fstream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>
using U=std::uint64_t;
using I=__int128_t;
constexpr I scale=I(1)<<64, log_lo=scale+I(0x95c01a39fbd6879fULL);
mpz_class power3(U k){mpz_class p;mpz_ui_pow_ui(p.get_mpz_t(),3,k);return p;}
void binary(const std::string &name,const mpz_class& value){
    std::vector<unsigned char>b((mpz_sizeinbase(value.get_mpz_t(),2)+7)/8);size_t n;
    mpz_export(b.data(),&n,1,1,1,0,value.get_mpz_t());
    std::ofstream f(name,std::ios::binary);f.write(reinterpret_cast<const char*>(b.data()),n);
    if(!f)throw std::runtime_error("writing "+name);
}
// The exact fallback is rarely required. The fixed-point interval has width u units.
bool nonnegative(U u,long h){
    if(h<0)return true;
    if(!u)return h==0;
    I d=I(u)*log_lo-I(h)*scale;
    if(d>=0)return true;
    if(d+I(u)<=0)return false;
    auto p=power3(u);return mpz_sizeinbase(p.get_mpz_t(),2)-1>=U(h);
}
struct Affine { mpz_class A; U h=0; };
class Compose {
    const std::vector<unsigned char>& w;
    std::map<U,mpz_class> factors;
public:
    Compose(const std::vector<unsigned char>& word):w(word){}
    Affine range(U first,U size){
        Affine a;
        if(size<=64){
            mpz_class term=1;
            for(U j=first;j<first+size;++j){
                a.A=3*a.A+term;a.h+=w[j];term<<=w[j];
            }
        }else{
            U left=size/2,right=size-left;
            a=range(first,left);auto b=range(first+left,right);
            auto it=factors.find(right);
            if(it==factors.end())it=factors.emplace(right,power3(right)).first;
            a.A=a.A*it->second+(b.A<<a.h);a.h+=b.h;
        }
        return a;
    }
};
