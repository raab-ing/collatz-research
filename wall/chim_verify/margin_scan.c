// For each n: simulate semi-map 256 steps, track running min margin.
// dip_L = -min_{i<=L} margin_i  (>=0 means orbit violated expanding by that much)
// n qualifies for (L,D) iff dip_L <= D.  We want min n per (L in {128,256}, D-bin).
// D bins: width 0.1 covering [0,20].  Only dips <= 20 matter (rare) -> cheap.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
#define STEPS 256
#define DB 201
static uint64_t best[2][DB];
int main(int argc,char**argv){
    uint64_t N = argc>1?strtoull(argv[1],0,10):1000000000ULL;
    int nth = argc>2?atoi(argv[2]):56;
    for(int i=0;i<2;i++)for(int j=0;j<DB;j++)best[i][j]=~0ULL;
    const long double rho=0.6309297535714574L;
    #pragma omp parallel num_threads(nth)
    {
        uint64_t lb[2][DB];
        for(int i=0;i<2;i++)for(int j=0;j<DB;j++)lb[i][j]=~0ULL;
        #pragma omp for schedule(dynamic,1<<18) nowait
        for(int64_t nn=1;nn<(int64_t)N;nn++){
            uint64_t n=(uint64_t)nn;
            unsigned __int128 x=n;
            long double marg=0; int s=0;
            long double m128=1e30L, m256=1e30L;
            for(int i=1;i<=STEPS;i++){
                int b=(int)(x&1);
                if(b){s++; marg += 1.0L-rho; x=(3*x+1)>>1;} else {marg += -rho; x>>=1;}
                if(marg<m256) m256=marg;
                if(i<=128 && marg<m128) m128=marg;
                if(x > (((unsigned __int128)1)<<120)) break;
            }
            double dip128 = -((double)m128), dip256 = -((double)m256);
            // dips can be very negative (still expanding) -> qualifies for D=0 too
            for(int li=0;li<2;li++){
                double dip = li==0?dip128:dip256;
                int b0 = (int)ceil(dip*10.0 - 1e-9); if(b0<0)b0=0; if(b0>=DB)continue;
                for(int b=b0;b<DB;b++) if(n<lb[li][b]) lb[li][b]=n;
            }
        }
        #pragma omp critical
        { for(int i=0;i<2;i++)for(int j=0;j<DB;j++) if(lb[i][j]<best[i][j]) best[i][j]=lb[i][j]; }
    }
    // print M(L,D): for each L, for D bins where best set, print D, min_n, log2
    const char* Ln[2]={"128","256"};
    for(int li=0;li<2;li++){
        printf("== L=%s ==\n",Ln[li]);
        uint64_t prev=~0ULL;
        for(int b=0;b<DB;b++){
            if(best[li][b]!=~0ULL && best[li][b]!=prev){
                double D=b*0.1;
                printf("D=%.1f min_n=%llu log2=%.3f c=%.4f\n",D,(unsigned long long)best[li][b],
                    log2((double)best[li][b]), log2((double)best[li][b])/sqrt(li==0?128.0:256.0));
                prev=best[li][b];
            }
        }
    }
    return 0;
}
