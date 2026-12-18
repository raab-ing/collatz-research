// Exact fresh-site search for pre-descent smaller Collatz visitors.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>
using U = unsigned __int128;
constexpr U INV3 = (U(0xaaaaaaaaaaaaaaaaULL)<<64) | U(0xaaaaaaaaaaaaaaabULL);
inline unsigned mod3(U x) {
    const unsigned r=uint64_t(x)%3+uint64_t(x>>64)%3;
    return r>=3?r-3:r;
}
inline U div3_exact(U x) {return x*INV3;}
const U N = 10573308525478815ULL;
int caps[52];
uint64_t nodes;
std::string answer;
U source;
std::string dec(U x) {
    std::string z;
    do {z.push_back(char('0'+x%10)); x/=10;} while(x);
    std::reverse(z.begin(),z.end()); return z;
}
U T(U x) {return x%2 ? (3*x+1)/2 : x/2;}
void signed_walk(uint64_t x,int used,int q,int cap) {
    caps[used]=std::max(caps[used],q);
    if(used<cap && x%3!=2) signed_walk(2*x+1,used+1,q,cap);
    if(x && x%3==0) signed_walk(2*x/3,used,q+1,cap);
}
bool visit(U x,int e) {
    ++nodes;
    if(x<=N) {source=x-1; answer.clear(); return true;}
    if(mod3(x)==1) return false;
    U pure[128]; pure[0]=x; int d=0;
    while(mod3(pure[d])==0) {
        pure[d+1]=2*div3_exact(pure[d]); ++d;
    }
    if(pure[d]<=N) {
        while(d && pure[d-1]<=N) --d;
        source=pure[d]-1; answer.assign(d,'O'); return true;
    }
    if(e && mod3(pure[d])==2 && visit(2*pure[d]-1,e-1)) {
        answer=std::string(d,'O')+"E"+answer; return true;
    }
    if(e>=2) {
        int low=std::max(0,d-caps[e]);
        for(int j=d-1;j>=low;--j) {
            if(visit(4*pure[j]-3,e-2)) {
                answer=std::string(j,'O')+"EE"+answer; return true;
            }
        }
    }
    return false;
}
int main(int argc,char** argv) {
    int from=argc>1?atoi(argv[1]):25, to=argc>2?atoi(argv[2]):from;
    assert(0<=from&&from<=to&&to<=49);
    signed_walk(0,0,0,to);
    for(int j=1;j<=to;++j) caps[j]=std::max(caps[j],caps[j-1]);
    U y=N,prev=0,peak=N;
    std::vector<U> orbit;
    while(y>=N) { orbit.push_back(y); peak=std::max(peak,y+1); y=T(y); }
    const U descent=y;
    assert(orbit.size()==165);
    assert(peak < ((U(-1)>>2)>>to));
    for(int e=from;e<=to;++e) {
        nodes=0;
        std::cout<<"{\"cap\":"<<e<<",\"hits\":[";
        int count=0;
        for(size_t a=0;a<orbit.size();++a) {
            y=orbit[a]; prev=a?orbit[a-1]:0;
            U x=y+1;
            answer.clear();
            bool got=false;
            if(a==0) got=visit(x,e);
            else if(mod3(x)==0 && prev%2==0) {
                got=visit(2*div3_exact(x),e); if(got) answer="O"+answer;
            } else if(mod3(x)==0 && e>=2) {
                got=visit(4*x-3,e-2); if(got) answer="EE"+answer;
            }
            if(got) {
                U w=y;
                int spent=0;
                for(char t:answer) {
                    if(t=='E'){w*=2;++spent;}
                    else {assert(w%3==2);w=(2*w-1)/3;}
                }
                assert(w==source&&spent<=e&&source<N);
                if(count++!=0) std::cout<<",";
                std::cout<<"["<<a<<","<<dec(y)<<","<<dec(source)
                         <<",\""<<answer<<"\"]";
            }
        }
        std::cout<<"],\"nodes\":"<<nodes<<",\"first_descent\":[165,"<<dec(descent)<<"]}"<<std::endl;
        if(count) break;
    }
}
