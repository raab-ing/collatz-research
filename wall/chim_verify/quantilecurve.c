// smooth bending measurement: high quantiles of lifetime per shell h=16..29.
// quantiles are sampling-robust unlike max — the clean scaling data.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <omp.h>
static int cmpd(const void*a,const void*b){return (*(double*)a>*(double*)b)?1:-1;}
int main(){
    printf("shell   q90    q99    q99.9   q99.99   max     q99.9/h   q99.9/h^2\n");
    for(int h=16;h<=29;h++){
        long long lo=(1LL<<(h-1))+1, hi=1LL<<h;
        long long N=(hi-lo)/2;
        if(N>4000000)N=4000000; // sample cap for big shells
        double* ls=malloc(N*sizeof(double));
        #pragma omp parallel for schedule(dynamic,4096)
        for(long long i=0;i<N;i++){
            long long stride=(hi-lo)/2/N;
            unsigned long long x=lo+2*i*stride;
            long long t=0;
            while(x!=1 && t<20000){ x=(x&1)?(3*x+1)/2:x/2; t++; }
            ls[i]=t;
        }
        qsort(ls,N,sizeof(double),cmpd);
        double q90=ls[(long long)(0.9*(N-1))],q99=ls[(long long)(0.99*(N-1))],
               q999=ls[(long long)(0.999*(N-1))],q9999=ls[(long long)(0.9999*(N-1))],mx=ls[N-1];
        printf(" %3d   %5.0f  %5.0f  %6.0f  %7.0f  %6.0f   %.2f     %.3f\n",h,q90,q99,q999,q9999,mx,q999/h,q999/(h*h));
        fflush(stdout);
        free(ls);
    }
    return 0;
}
