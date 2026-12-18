#include <algorithm>
#include <cstdlib>
#include <functional>
#include <iostream>
#include <limits>
#include <string>

using U=__uint128_t;
std::string dec(U n) {
    std::string s;
    do { s.push_back('0'+n%10); n/=10; } while(n);
    std::reverse(s.begin(),s.end());
    return s;
}
int main(int argc,char**argv) {
    if(argc!=3)return 2;
    int first=std::stoi(argv[1]),cap=std::stoi(argv[2]);
    constexpr int floor_bit=71;
    if(first<1||first>=floor_bit||cap<1)return 2;
    std::string token;
    int left;
    while(std::cin>>token) {
        if(!(std::cin>>left))return 2;
        U root=0;
        for(char c:token) {
            if(c<'0'||c>'9')return 2;
            root=10*root+(c-'0');
            if(root>=(U(1)<<first))return 2;
        }
        int weight=__builtin_popcountll(static_cast<unsigned long long>(root))+
            __builtin_popcountll(static_cast<unsigned long long>(root>>64));
        if(!(root&1)||root==1||left<1||left>floor_bit-first||weight+left!=12)return 2;
        unsigned long long count=0;
        int longest=0;
        U witness=0;
        std::function<void(U,int,int)> visit=[&](U n,int lo,int k) {
            if(k) {
                for(int p=lo;p<=floor_bit-k;++p)visit(n+(U(1)<<p),p+1,k-1);
                return;
            }
            ++count;
            U x=n;
            for(int j=1;j<=cap;++j) {
                if(x&1) {
                    if(x>(std::numeric_limits<U>::max()-1)/3)std::exit(4);
                    x=3*x+1;
                }
                x>>=1;
                if(x<n) {
                    if(j>longest||(j==longest&&n<witness)) {longest=j;witness=n;}
                    return;
                }
            }
            std::cerr<<"no drop within cap for "<<dec(n)<<'\n';
            std::exit(3);
        };
        visit(root,first,left);
        std::cout<<dec(root)<<' '<<left<<' '<<count<<' '<<longest<<' '<<dec(witness)<<'\n';
    }
    return std::cin.eof() ? 0 : 2;
}
