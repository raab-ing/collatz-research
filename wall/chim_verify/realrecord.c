// REAL record curve: max accelerated lifetime in dyadic shells [2^{h-1},2^h)
// fit exponent: is it really quadratic in h? verify folklore ourselves.
#include <stdio.h>
#include <math.h>
int main(){
    printf("shell h   max-life   seed       0.45h^2   life/h^2\n");
    for(int h=8;h<=24;h++){
        long long lo=(1LL<<(h-1))+1, hi=1LL<<h;
        long long best=0,bestseed=0;
        for(long long seed=lo;seed<hi;seed+=2){
            unsigned long long x=seed;
            long long t=0;
            while(x!=1 && t<5000){ x=(x&1)?(3*x+1)/2:x/2; t++; }
            if(t>best){best=t;bestseed=seed;}
        }
        printf(" %3d     %6lld   %9lld   %7.1f   %.3f\n",h,best,bestseed,0.45*h*h,(double)best/(h*h));
    }
    return 0;
}
