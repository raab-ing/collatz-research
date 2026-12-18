#include <stdio.h>
#include <stdlib.h>
#include <math.h>
// SB(m,B) = #{odd x<2^B : tau_PSC(x)>=m}; output table for m in steps.
static int fl[70000];
int main(int argc,char**argv){
    int B = argc>1?atoi(argv[1]):24;
    int mmax = argc>2?atoi(argv[2]):500;
    int mstep = argc>3?atoi(argv[3]):10;
    double gamma = log(2.0)/log(3.0);
    for(int t=0;t<70000;t++) fl[t]=(int)floor(gamma*t+1e-9);
    unsigned long long lim = 1ULL<<B;
    static unsigned long long cnt[7000];
    for(unsigned long long x=1;x<lim;x+=2){
        unsigned long long v=x; int o=0; int tau=0;
        for(int i=0;i<mmax && i<69000;i++){
            int bit=v&1; o+=bit;
            if(o < fl[i+1]+1) break;
            tau=i+1; v = bit?(3*v+1)/2:v/2;
        }
        for(int m=1;m<=tau && m<=mmax;m++) cnt[m]++;
    }
    double beta=0.948437;
    printf("B=%d  m : SB count : pred=2^(B-(1-beta)m) : ratio\n",B);
    for(int m=mstep;m<=mmax;m+=mstep){
        double pred = ldexp(1.0, B-(1-beta)*m); // may underflow->0
        double r = pred>0? cnt[m]/pred : -1;
        printf("m=%4d SB=%8llu pred=%12.1f ratio=%.4f\n",m,cnt[m],pred,r);
    }
    return 0;
}
