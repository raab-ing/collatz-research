#include <stdio.h>
#include <math.h>
#include <stdlib.h>
int main(int argc,char**argv){
    unsigned long long x = argc>1?strtoull(argv[1],0,10):27;
    long maxsteps = argc>2?atol(argv[2]):10000000;
    double theta=log2(3.0);
    unsigned long long v=x; long t=0; int ones=0; long surv=0;
    while(t<maxsteps){
        int bit=v&1;
        if(bit){
            if(ones>=1){
                if((double)t >= (double)ones*theta - 1e-12){ printf("x=%llu surv=%ld (fail at bit %ld, ones %d)\n",x,surv,t,ones); return 0; }
                surv=t;
            }
            ones++; v=(3*v+1)>>1;
        } else v>>=1;
        t++;
        if(v==1){ printf("x=%llu reached 1 at step %ld, surv=%ld\n",x,t,surv); return 0; }
    }
    printf("x=%llu no fail in %ld steps, surv=%ld\n",x,t,surv);
    return 0;
}
