#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>
#define MAXI 1024
#define REC_MIN 100
static int thr[MAXI+1];
int main(int argc,char**argv){
    long long N = argc>1? atoll(argv[1]) : 10000000000LL;
    int nthreads = argc>2? atoi(argv[2]) : 56;
    const char* recfile = argc>3? argv[3] : "e_scan3_records";
    long double rho = log2l(2.0L)/log2l(3.0L);
    for(int i=1;i<=MAXI;i++) thr[i]=(int)floorl(i*rho)+1;
    long long **fh = malloc(nthreads*sizeof(long long*));
    for(int t=0;t<nthreads;t++){ fh[t]=malloc((MAXI+1)*sizeof(long long)); for(int i=0;i<=MAXI;i++)fh[t][i]=-1; }
    long long *maxE = calloc(nthreads,sizeof(long long));
    long long *argmax = calloc(nthreads,sizeof(long long));
    // per-thread record buffers
    long long **recs = malloc(nthreads*sizeof(long long*));
    long long *nrec = calloc(nthreads,sizeof(long long));
    long long *cap = calloc(nthreads,sizeof(long long));
    for(int t=0;t<nthreads;t++){ cap[t]=1<<20; recs[t]=malloc(cap[t]*2*sizeof(long long)); }
    unsigned long long overflow_count = 0;
    double t0 = omp_get_wtime();
    #pragma omp parallel for num_threads(nthreads) schedule(static)
    for(long long n=3;n<=N;n++){
        int tid = omp_get_thread_num();
        __int128 v=n; int s=0,E=0,contracted=0,of=0;
        for(int i=1;i<=MAXI;i++){
            int bit=(int)(v&1);
            if(bit){ if(v > (((unsigned __int128)-1)-1)/3) {of=1;break;} v=(3*v+1)>>1; s++; }
            else v>>=1;
            if(s>=thr[i])E=i;else{contracted=1;break;}
        }
        if(of){ __sync_fetch_and_add(&overflow_count,1); continue; }
        if(!contracted)E=MAXI;
        if(E>maxE[tid]){maxE[tid]=E;argmax[tid]=n;}
        for(int L=1;L<=E;L++)if(fh[tid][L]<0)fh[tid][L]=n;
        if(E>=REC_MIN){
            if(nrec[tid]>=cap[tid]){ cap[tid]*=2; recs[tid]=realloc(recs[tid],cap[tid]*2*sizeof(long long)); }
            recs[tid][2*nrec[tid]]=n; recs[tid][2*nrec[tid]+1]=E; nrec[tid]++;
        }
    }
    double t1 = omp_get_wtime();
    printf("# threads=%d N=%lld time=%.1fs overflow=%llu\n",nthreads,N,t1-t0,overflow_count);
    long long gm=0; for(int t=0;t<nthreads;t++)if(maxE[t]>gm)gm=maxE[t];
    printf("# global maxE=%lld\n",gm);
    for(int L=10;L<=MAXI;L++){
        long long best=-1;
        for(int t=0;t<nthreads;t++)if(fh[t][L]>0&&(best<0||fh[t][L]<best))best=fh[t][L];
        if(best>0)printf("%d %lld %.6f\n",L,best,log2((double)best));
    }
    for(int t=0;t<nthreads;t++)if(maxE[t]>0)printf("# thread %d maxE=%lld at n=%lld nrec=%lld\n",t,maxE[t],argmax[t],nrec[t]);
    for(int t=0;t<nthreads;t++){
        char fn[256]; snprintf(fn,256,"%s_%d.txt",recfile,t);
        FILE*f=fopen(fn,"w");
        if(f){ for(long long k=0;k<nrec[t];k++)fprintf(f,"%lld %lld\n",recs[t][2*k],recs[t][2*k+1]); fclose(f); }
        free(recs[t]);
    }
    return 0;
}
