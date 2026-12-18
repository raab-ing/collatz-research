// Multi-delta meander scan: for a in 0..AMAX, E_a(n) = longest initial run
// where s_i + a >= (i+a)*rho for all prefixes i (i.e. 3^{s_i+a} >= 2^{i+a}).
// a=0 is pure expanding. firsthit_a[L] = min n with E_a(n) >= L  ~ m_{delta_a}(L).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>
#define MAXI 1024
#define AMAX 40
static int thr[MAXI+AMAX+2];
int main(int argc,char**argv){
    long long N = argc>1? atoll(argv[1]) : 10000000000LL;
    int nthreads = argc>2? atoi(argv[2]) : 56;
    long double rho = log2l(2.0L)/log2l(3.0L);
    for(int i=1;i<=MAXI+AMAX+1;i++) thr[i]=(int)floorl(i*rho)+1;
    // fh[t][a][L]
    long long ***fh = malloc(nthreads*sizeof(long long**));
    for(int t=0;t<nthreads;t++){ fh[t]=malloc((AMAX+1)*sizeof(long long*));
        for(int a=0;a<=AMAX;a++){ fh[t][a]=malloc((MAXI+1)*sizeof(long long));
            for(int i=0;i<=MAXI;i++)fh[t][a][i]=-1; } }
    long long *maxEa = calloc(nthreads*(AMAX+1),sizeof(long long));
    long long *arga = calloc(nthreads*(AMAX+1),sizeof(long long));
    unsigned long long overflow_count=0;
    double t0=omp_get_wtime();
    #pragma omp parallel for num_threads(nthreads) schedule(static)
    for(long long n=3;n<=N;n++){
        int tid=omp_get_thread_num();
        __int128 v=n; int s=0;
        char alive[AMAX+1]; int Ea[AMAX+1];
        for(int a=0;a<=AMAX;a++){alive[a]=1;Ea[a]=0;}
        int any=1;
        for(int i=1;i<=MAXI && any;i++){
            int bit=(int)(v&1);
            if(bit){ if(v>(((unsigned __int128)-1)-1)/3){any=0;break;} v=(3*v+1)>>1; s++; }
            else v>>=1;
            any=0;
            for(int a=0;a<=AMAX;a++) if(alive[a]){
                if(s+a>=thr[i+a]) Ea[a]=i; else alive[a]=0;
                if(alive[a])any=1;
            }
        }
        if(!any && 0){}
        for(int a=0;a<=AMAX;a++){
            int E=Ea[a];
            if(E>maxEa[tid*(AMAX+1)+a]){maxEa[tid*(AMAX+1)+a]=E;arga[tid*(AMAX+1)+a]=n;}
            for(int L=1;L<=E;L++) if(fh[tid][a][L]<0) fh[tid][a][L]=n;
        }
    }
    double t1=omp_get_wtime();
    printf("# threads=%d N=%lld time=%.1fs\n",nthreads,N,t1-t0);
    for(int a=0;a<=AMAX;a++){
        long long gm=0; for(int t=0;t<nthreads;t++)if(maxEa[t*(AMAX+1)+a]>gm)gm=maxEa[t*(AMAX+1)+a];
        printf("# a=%d global maxE=%lld\n",a,gm);
    }
    // merged firsthit per a, print sparse: only L where value changes
    for(int a=0;a<=AMAX;a++){
        printf("== a=%d ==\n",a);
        long long prev=-1;
        for(int L=10;L<=MAXI;L++){
            long long best=-1;
            for(int t=0;t<nthreads;t++)if(fh[t][a][L]>0&&(best<0||fh[t][a][L]<best))best=fh[t][a][L];
            if(best>0&&best!=prev){printf("%d %lld %.4f\n",L,best,log2((double)best));prev=best;}
        }
    }
    for(int t=0;t<nthreads;t++)for(int a=0;a<=AMAX;a++)free(fh[t][a]);
    return 0;
}
