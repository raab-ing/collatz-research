// noise evolution for the critical Sturmian/mechanical word (H=1 stratum):
// bits w_t = 1 iff floor((t+1)gamma)-floor(t gamma)=1-ish odd-position lattice
// compare with typical orbit noise ~O(1)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
int main(){
    double n=0.0; int W=0;
    printf("Sturmian critical word: noise growth\n");
    int fl_prev=0;
    for(int t=1;t<=200;t++){
        // mechanical odd positions: bit 1 iff the lattice step produces an odd
        // H=1 word: W_t = floor(t gamma)+1 always -> bit w_t = (floor(t gamma)+1)-(floor((t-1)gamma)+1)
        int Wt = (int)(gam*t+1e-9)+1;
        int Wtm1 = (int)(gam*(t-1)+1e-9)+1;
        int b = Wt-Wtm1;
        n = b? (3*n+1)/2 : n/2;
        W=Wt;
        if(t%20==0||t<=6)printf("  t=%3d noise-lg=%7.3f noise/t=%.4f (linear would be ~const)\n",t,log2(n),n/t);
    }
    // compare: noise if bits were anti-correlated (max noise suppression)
    printf("final: lg2 noise at t=200: %.3f bits\n",log2(n));
    return 0;
}
