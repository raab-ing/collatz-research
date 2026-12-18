// THE BENDING TEST: exhaustive max lifetime in shells to h=29.
// prediction: life/h^2 declines; exponent bends toward linear slope ~11h
#include <stdio.h>
#include <math.h>
#include <omp.h>
int main(){
    printf("h    max-life   seed        life/h^2   life/h     exponent-est\n");
    double prevlife=0;
    for(int h=25;h<=29;h++){
        long long lo=(1LL<<(h-1))+1, hi=1LL<<h;
        long long best=0,bestseed=0;
        #pragma omp parallel for schedule(dynamic,4096) 
        for(long long seed=lo;seed<hi;seed+=2){
            unsigned long long x=seed;
            long long t=0;
            while(x!=1 && t<8000){ x=(x&1)?(3*x+1)/2:x/2; t++; }
            #pragma omp critical
            if(t>best){best=t;bestseed=seed;}
        }
        printf("%3d  %7lld   %10lld   %.3f      %.2f\n",h,best,bestseed,(double)best/(h*h),(double)best/h);
        fflush(stdout);
        prevlife=best;
    }
    return 0;
}
