// Killed meander chain: E_t = o_t - floor(gamma*t) >= 1.
// e_t = floor(gamma*(t+1))-floor(gamma*t) in {0,1}; E_{t+1}=E_t+b-e, b in{0,1}.
// Ext(j,E,s) = #bit-strings length s keeping E>=1, starting at time j height E.
// N(m) = sum over first-bit=1 paths = Ext-path count to time m.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef long double ld;
int main(int argc,char**argv){
    int M=argc>1?atoi(argv[1]):60;
    int EMAX=argc>2?atoi(argv[2]):60;
    double gamma=log(2.0)/log(3.0);
    // e[t] for transition t->t+1 (t=0..M-1): floor(gamma*(t+1))-floor(gamma*t)
    int *e=malloc((M+2)*sizeof(int));
    for(int t=0;t<=M;t++) e[t]=(int)floor(gamma*(t+1))- (int)floor(gamma*t);
    // DP forward: ways[j][E] = #paths reaching time j at height E (E>=1)
    // ways[0][E0=0]=1 but E0=0 not >=1 - handle start: at t=0 E=0, first step forced?
    // Actually condition E_t>=1 for t>=1. Start E_0=0 (o_0=0,floor=0).
    // transition from E=0 at t=0: E_1 = 0 + b - e[0]; e[0]=floor(gamma)-floor(0)=0-0=0? floor(0.63)=0
    // so E_1=b in {0,1}; need E_1>=1 -> b=1 forced (odd seed) good.
    static ld ways[505][128]; memset(ways,0,sizeof ways);
    ways[0][0]=1.0L;
    for(int t=0;t<M;t++){
        for(int E=0;E<EMAX;E++){
            ld w=ways[t][E]; if(w==0)continue;
            for(int b=0;b<=1;b++){
                int E2=E+b-e[t];
                if(E2>=1 && E2<EMAX) ways[t+1][E2]+=w;
            }
        }
    }
    // N(m) = sum_E ways[m][E]  (paths surviving to time m, E_m>=1)
    for(int m=10;m<=M;m+=10){
        ld N=0; for(int E=1;E<EMAX;E++)N+=ways[m][E];
        printf("N(%d)=%.6Le  log2=%.4f\n",m,N,log2((double)N)/m* m/m*0+ (double)(log2l(N)/m));
    }
    // check specific
    ld N12=0;for(int E=1;E<EMAX;E++)N12+=ways[12][E];
    ld N30=0;for(int E=1;E<EMAX;E++)N30+=ways[30][E];
    printf("check N(12)=%.0f (expect 226)  N(30)=%.0f (expect 12771274)\n",(double)N12,(double)N30);
    // dump ways table for Ext use: save binary
    FILE*f=fopen("ways.bin","wb");
    fwrite(ways,sizeof(ld),(M+1)*EMAX,f);fclose(f);
    fprintf(stderr,"saved ways.bin (%dx%d)\n",M+1,EMAX);
    return 0;
}
