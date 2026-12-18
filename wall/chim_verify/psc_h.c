// For each odd x: output x, surv_bits, and meander height S_t=ones-gamma*t at checkpoints
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdlib.h>
typedef unsigned long long u64;
int main(int argc,char**argv){
    u64 xmax = argc>1?strtoull(argv[1],0,10):16777216;
    long maxsteps = argc>2?atol(argv[2]):3000;
    int cm1=argc>3?atoi(argv[3]):20, cm2=argc>4?atoi(argv[4]):60, cm3=argc>5?atoi(argv[5]):100;
    double theta=log2(3.0), gamma=log(2.0)/log(3.0);
    for(u64 x=1;x<=xmax;x+=2){
        u64 v=x; long t=0; int ones=0; long surv=0;
        double S1=-1e9,S2=-1e9,S3=-1e9; int h1=0,h2=0,h3=0;
        int fail=0;
        while(t<maxsteps){
            int bit=v&1;
            if(bit){
                if(ones>=1){
                    if((double)t >= (double)ones*theta - 1e-12){ fail=1; break; }
                    surv=t;
                }
                ones++; v=(3*v+1)>>1;
            } else v>>=1;
            t++;
            // checkpoints: S at bit index t (after processing t bits? use ones-gamma*t)
            if(t==cm1){S1=ones-gamma*t;h1=1;}
            if(t==cm2){S2=ones-gamma*t;h2=1;}
            if(t==cm3){S3=ones-gamma*t;h3=1;}
            if(v==1 && t>10) break;
        }
        if(!fail) surv=t;
        printf("%llu %ld %.4f %.4f %.4f\n",x,surv,S1,S2,S3);
    }
    return 0;
}
