// Long-horizon exact meander simulation for memory statistics.
// Builds survival table by backward recursion in (a,b) lattice coords,
// then simulates h-transformed meanders for tmax steps.
#include <cstdio>
#include <vector>
#include <cmath>
#include <random>
#include <cstring>
using namespace std;

static const double ALPHA=1.5849625007211562;
static const double RHO=1.0/ALPHA;

int main(int argc,char**argv){
    int T=argc>1?atoi(argv[1]):3000;      // horizon
    int tmax=argc>2?atoi(argv[2]):2000;   // simulation length
    long nsim=argc>3?atol(argv[3]):20000;
    int N=2*T+4;
    printf("building survival T=%d N=%d\n",T,N);
    // positivity: x = alpha a - b > 0  (strict); exact enough in double for a,b<=2T
    // (lattice near-misses ~1e-3 in this range)
    vector<double> S((size_t)N*N,1.0), nS((size_t)N*N,0.0);
    vector<char> pos((size_t)N*N,0);
    for(int a=0;a<N;a++)for(int b=0;b<N;b++){
        double x=ALPHA*a-b;
        if(x>1e-11 || (a==0&&b==0)) pos[(size_t)a*N+b]=1;
    }
    double* cur=S.data(); double* nxt=nS.data();
    for(int rem=1;rem<=T;rem++){
        #pragma omp parallel for schedule(static)
        for(int a=0;a<N;a++){
            for(int b=0;b<N;b++){
                size_t i=(size_t)a*N+b;
                if(!pos[i]){nxt[i]=0.0;continue;}
                double up=(a+1<N&&b+1<N)?cur[(size_t)(a+1)*N+(b+1)]:0.0;
                double dn=(b+1<N)?cur[(size_t)a*N+(b+1)]:0.0;
                nxt[i]=RHO*up+(1.0-RHO)*dn;
            }
        }
        swap(cur,nxt);
    }
    printf("S00=%.6e  (expect ~%.6e)\n",cur[0],0.667/sqrt((double)T));
    // simulate
    mt19937_64 rng(12345);
    vector<double> mems(nsim);
    // checkpoints for mean growth curve
    int nchk=64; vector<double> chkmem(nchk,0.0); vector<long> chkcnt(nchk,0);
    #pragma omp parallel for schedule(dynamic,256)
    for(long i=0;i<nsim;i++){
        mt19937_64 r(12345+i*7919);
        int a=0,b=0; double mem=0.0;
        int ci=0;
        for(int t=0;t<tmax;t++){
            int bb=b+1;
            if(a+1>=N||bb>=N)break;
            double sa=cur[(size_t)a*N+b];
            if(sa<=0)break;
            double up=cur[(size_t)(a+1)*N+bb];
            double dn=cur[(size_t)a*N+bb];
            double pu=RHO*up/sa, pd=(1.0-RHO)*dn/sa;
            double tot=pu+pd;
            if(tot<=0)break;
            double u=(double)r()/(double)UINT64_MAX;
            if(u<pu/tot){
                mem+=pow(2.0,-(ALPHA*a-b));
                a=a+1;
            }
            b=bb;
            // checkpoint at t+1 powers-of-2-ish grid
            if(ci<nchk && t+1==(1<<(ci+4))){ chkmem[ci]+=mem; chkcnt[ci]++; ci++; }
        }
        mems[i]=mem;
    }
    // stats
    double mean=0,m2=0;
    for(long i=0;i<nsim;i++){mean+=mems[i];m2+=mems[i]*mems[i];}
    mean/=nsim; m2/=nsim;
    printf("meander tmax=%d nsim=%ld: mean=%.4f var=%.4f\n",tmax,nsim,mean,m2-mean*mean);
    printf("mean growth at checkpoints (t, mean so far):\n");
    for(int c=0;c<nchk;c++) if(chkcnt[c]) printf("  t=%d mean=%.4f\n",(1<<(c+4)),chkmem[c]/chkcnt[c]);
    // characteristic at 1/27
    double cr=0,ci2=0;
    for(long i=0;i<nsim;i++){double ph=-2.0*M_PI*mems[i]/27.0; cr+=cos(ph); ci2+=sin(ph);}
    cr/=nsim; ci2/=nsim;
    printf("char 1/27: |phi|=%.5f arg/pi=%.4f\n",hypot(cr,ci2),atan2(ci2,cr)/M_PI);
    // save samples
    FILE* f=fopen("data/meander-long-samples.bin","wb");
    fwrite(mems.data(),sizeof(double),nsim,f); fclose(f);
    printf("saved %ld samples\n",nsim);
    return 0;
}
