#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
#include <gmpxx.h>

using Z = mpz_class;
constexpr unsigned B = 12, N = 1u << B, DEFAULT_CAP = 2000;
unsigned LIMIT = DEFAULT_CAP;
struct Rule { unsigned long mult, off, minmult; };
std::array<Rule, N> rule;
void make_rules() {
    for (unsigned r = 0; r < N; ++r) {
        unsigned long x = r, a = N, m = a;
        for (unsigned j = 0; j < B; ++j) {
            if (x & 1) { x = 3*x + 1; a *= 3; }
            x >>= 1; a >>= 1;
            m = std::min(a,m);
        }
        rule[r] = {a,x,m};
    }
}
int sigma(const Z& n, const Z& at, unsigned t) {
    static Z x,q,h;
    x=at;
    while(t<LIMIT) {
        if (t+B<=LIMIT) {
            auto const& f=rule[mpz_get_ui(x.get_mpz_t())&(N-1)];
            mpz_fdiv_q_2exp(q.get_mpz_t(),x.get_mpz_t(),B);
            mpz_mul_ui(h.get_mpz_t(),q.get_mpz_t(),f.minmult);
            if(h>=n) {
                mpz_mul_ui(x.get_mpz_t(),q.get_mpz_t(),f.mult);
                mpz_add_ui(x.get_mpz_t(),x.get_mpz_t(),f.off);
                t+=B;
                continue;
            }
        }
        for(unsigned j=0;j<B&&t<LIMIT;++j) {
            if(mpz_odd_p(x.get_mpz_t())) {
                mpz_mul_ui(x.get_mpz_t(),x.get_mpz_t(),3);
                mpz_add_ui(x.get_mpz_t(),x.get_mpz_t(),1);
            }
            mpz_fdiv_q_2exp(x.get_mpz_t(),x.get_mpz_t(),1);
            ++t;
            if(x<n)return t;
        }
    }
    std::cerr<<"No descent at limit: "<<n<<"\n";std::exit(3);
}
// Sparse-tail traversal: Collatz dot 2. Block rule above adapted from
// Collatz dot 3's weight-ten replay in research/first-descent.md.
struct Row {
    unsigned long prefixes=0, completed=0, below_floor=0;
    int bound=0, literal_max=0;
    Z witness=0;
};
const Z floor_start=Z(1)<<71;
// For a prefix of length t, q >= min_odd[t] iff 3^q >= 2^t.
std::vector<Z> pow3;
std::vector<unsigned> min_odd;
void make_thresholds() {
    pow3.assign(LIMIT+1,1);
    min_odd.assign(LIMIT+1,0);
    for(unsigned j=1;j<=LIMIT;++j) pow3[j]=3*pow3[j-1];
    Z pow2=1;
    unsigned q=0;
    for(unsigned t=1;t<=LIMIT;++t) {
        pow2 <<= 1;
        while(pow3[q]<pow2)++q;
        min_odd[t]=q;
    }
}
void visit(const Z& n,int left,int lo,Row& row,
           const Z& at,unsigned t,unsigned q) {
    int j=sigma(n,at,t);
    row.bound=std::max(j,row.bound);
    if(!left) {
        ++row.completed;
        if(j>row.literal_max||(j==row.literal_max&&n<row.witness)) {
            row.literal_max=j; row.witness=n;
        }
        return;
    }
    ++row.prefixes;
    Z bit=Z(1)<<lo,child,walk=at,arrive;
    // The carried prefix through t already passed the coefficient guard.
    bool safe=true;
    for(int p=lo;p<j;++p,bit<<=1) {
        child=n+bit;
        if(left==1&&child<floor_start) {
            ++row.below_floor;
            continue;
        }
        while(safe && t<(unsigned)p) {
            if(mpz_odd_p(walk.get_mpz_t())) {
                mpz_mul_ui(walk.get_mpz_t(),walk.get_mpz_t(),3);
                mpz_add_ui(walk.get_mpz_t(),walk.get_mpz_t(),1);
                ++q;
            }
            mpz_fdiv_q_2exp(walk.get_mpz_t(),walk.get_mpz_t(),1);
            ++t;
            if(q<min_odd[t])safe=false;
        }
        if(safe) {
            arrive=walk+pow3[q];
            visit(child,left-1,p+1,row,arrive,t,q);
        } else {
            visit(child,left-1,p+1,row,child,0,0);
        }
    }
}
int main(int argc,char**argv) {
    if(argc!=4&&argc!=5)return 2;
    LIMIT=std::stoul(argv[3]);
    Row row;
    make_rules();
    make_thresholds();
    const Z seed(argv[1]);
    visit(seed,std::stoi(argv[2]),argc==5?std::stoi(argv[4]):22,row,seed,0,0);
    std::cout<<argv[1]<<" "<<row.prefixes<<" "<<row.completed<<" "
             <<row.below_floor<<" "<<row.bound<<" "<<row.literal_max<<" "
             <<row.witness<<"\n";
}
