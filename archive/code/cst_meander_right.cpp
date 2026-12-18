// Right-edge backward meander, long-horizon.
// Backward walk: bit1 (prob rho) -> (a+1,b+1) height change -beta;
//                bit0 (prob 1-rho) -> (a,b+1) height change +1.
// Backward height x' = y - alpha a + b, positivity x'>0.
// Start at exact endpoint height y = alpha*dy - ky.
// Memory increment on backward bit1: 2^{-x'_after}.
#include <cstdio>
#include <vector>
#include <cmath>
#include <random>
using namespace std;
static const double ALPHA=1.5849625007211562;
static const double RHO=1.0/ALPHA;
int main(int argc,char**argv){
    int T=argc>1?atoi(argv[1]):3000;
    int tmax=argc>2?atoi(argv[2]):2000;
    long nsim=argc>3?atol(argv[3]):20000;
    int dy=argc>4?atoi(argv[4]):2964;   // parent weight for s=3 layer (4701,2966)
    int ky=argc>5?atoi(argv[5]):4697;
    int N=2*T+4;
    double y=ALPHA*dy-ky;
    printf("right edge: y=%.6f T=%d tmax=%d\n",y,T,tmax);
    vector<double> S((size_t)N*N,1.0), nS((size_t)N*N,0.0);
    vector<char> pos((size_t)N*N,0);
    for(int a=0;a<N;a++)for(int b=0;b<N;b++){
        double xp=y-ALPHA*a+b;
        if(xp>1e-11) pos[(size_t)a*N+b]=1;
    }
    double* cur=S.data(); double* nxt=nS.data();
    for(int rem=1;rem<=T;rem++){
        #pragma omp parallel for schedule(static)
        for(int a=0;a<N;a++)for(int b=0;b<N;b++){
            size_t i=(size_t)a*N+b;
            if(!pos[i]){nxt[i]=0.0;continue;}
            double up=(a+1<N&&b+1<N)?cur[(size_t)(a+1)*N+(b+1)]:0.0; // bit1 prob rho
            double dn=(b+1<N)?cur[(size_t)a*N+(b+1)]:0.0;            // bit0 prob 1-rho
            nxt[i]=RHO*up+(1.0-RHO)*dn;
        }
        swap(cur,nxt);
    }
    printf("S00=%.6e\n",cur[0]);
    vector<double> mems(nsim);
    int nchk=64; vector<double> chkmem(nchk,0.0); vector<long> chkcnt(nchk,0);
    #pragma omp parallel for schedule(dynamic,256)
    for(long i=0;i<nsim;i++){
        mt19937_64 r(99991+i*7919);
        int a=0,b=0; double mem=0.0; int ci=0;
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
                double xp=y-ALPHA*(a+1)+bb;  // backward height after the step
                mem+=pow(2.0,-xp);
                a=a+1;
            }
            b=bb;
            if(ci<nchk && t+1==(1<<(ci+4))){ chkmem[ci]+=mem; chkcnt[ci]++; ci++; }
        }
        mems[i]=mem;
    }
    double mean=0,m2=0;
    for(long i=0;i<nsim;i++){mean+=mems[i];m2+=mems[i]*mems[i];}
    mean/=nsim; m2/=nsim;
    printf("right meander: mean=%.4f var=%.4f\n",mean,m2-mean*mean);
    printf("growth:\n");
    for(int c=0;c<nchk;c++) if(chkcnt[c]) printf("  t=%d mean=%.4f\n",(1<<(c+4)),chkmem[c]/chkcnt[c]);
    double cr=0,ci2=0;
    for(long i=0;i<nsim;i++){double ph=-2.0*M_PI*mems[i]/27.0; cr+=cos(ph); ci2+=sin(ph);}
    cr/=nsim; ci2/=nsim;
    printf("char 1/27: |phiR|=%.5f arg/pi=%.4f\n",hypot(cr,ci2),atan2(ci2,cr)/M_PI);
    FILE* f=fopen("data/meander-right-long-samples.bin","wb");
    fwrite(mems.data(),sizeof(double),nsim,f); fclose(f);
    return 0;
}
