// S(L) = min n with raw stopping time sigma(n) > L.
// scan n=1..N, compute sigma(n) (raw Collatz steps to reach 1), record min n per sigma.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
#define MAXS 4096
static uint64_t best[MAXS]; // best[L] = min n with sigma > L  -> store min n for each sigma value
static uint64_t minsig[MAXS]; // minsig[s] = min n with sigma == s... simpler: for each n with sigma=s, candidate for S(L) for all L<s -> track min n per s then prefix-min
int main(int argc,char**argv){
    uint64_t N = argc>1?strtoull(argv[1],0,10):1000000000ULL;
    int nth = argc>2?atoi(argv[2]):56;
    for(int i=0;i<MAXS;i++){best[i]=~0ULL;}
    // per-thread then merge: store min n for each sigma s
    uint64_t (*local)[MAXS] = calloc((size_t)nth*MAXS,sizeof(uint64_t));
    if(!local){fprintf(stderr,"alloc fail\n");return 1;}
    for(int t=0;t<nth;t++)for(int i=0;i<MAXS;i++)local[t][i]=~0ULL;
    #pragma omp parallel for num_threads(nth) schedule(dynamic,1<<20)
    for(int64_t nn=1;nn<(int64_t)N;nn++){
        int tid=omp_get_thread_num();
        uint64_t x=(uint64_t)nn; int s=0;
        // raw Collatz with overflow guard; cap sigma at MAXS
        while(x!=1 && s<MAXS){
            if(x&1){ if(x>(((uint64_t)-1)-1)/3){s=MAXS;break;} x=3*x+1; }
            else x>>=1;
            s++;
        }
        if(s<MAXS && x==1){
            if(nn<local[tid][s]) local[tid][s]=nn;
        }
    }
    // merge: minsig[s] = min over threads of local[t][s]
    // then S(L) = min{n : sigma(n) > L} = min over s>L of minsig[s] -> suffix minimum
    uint64_t suf=~0ULL;
    // print sigma, min-n-with-that-sigma, and S(sigma-1)=min n with sigma>=sigma
    // S(L) for L = s-1 = min n with sigma >= s = suffix min from s upward
    // do suffix pass
    static uint64_t sufmin[MAXS];
    suf=~0ULL;
    for(int s=MAXS-1;s>=0;s--){
        uint64_t m=~0ULL;
        for(int t=0;t<nth;t++) if(local[t][s]<m) m=local[t][s];
        if(m<suf) suf=m;
        sufmin[s]=suf; // min n with sigma >= s
    }
    // output: for sigma s, S(s-1)=sufmin[s] = min n needing >=s steps; print sparse records (when sufmin decreases)
    uint64_t prev=~0ULL;
    for(int s=1;s<MAXS;s++){
        if(sufmin[s]!=prev){ printf("sigma>=%d min_n=%llu log2=%.2f\n",s,(unsigned long long)sufmin[s],sufmin[s]>1?__builtin_log2((double)sufmin[s]):-1); prev=sufmin[s]; }
    }
    return 0;
}
