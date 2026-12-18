// tau_PSC(x): #parity bits of x's orbit staying above gamma-staircase (PSC)
// condition at letter boundaries: W_r < r*theta, theta=log2(3)
// letters = runs '1' + zeros; W_r = bit-index of (r+1)-th '1' = bits through letter r
#include <stdio.h>
#include <math.h>
#include <stdlib.h>
typedef unsigned long long u64;
int main(int argc,char**argv){
    int xmax = argc>1?atoi(argv[1]):200000;
    int maxsteps = argc>2?atoi(argv[2]):2000000;
    double theta=log2(3.0);
    // for each odd x, simulate; track ones positions; check condition incrementally
    // W_r = current bit position when (r+1)-th '1' seen = bits before it
    // we check at each new '1' after the first: letter r completed with W_r = pos of this '1'
    // pos counts bits 0..t-1 -> W_r = t (bits before current '1' at index t)
    for(u64 x=1;x<=(u64)xmax;x+=2){
        u64 v=x; long t=0; int ones=0; long surv=0; int fail=0;
        // we need positions of ones; check when a '1' arrives and ones>=1 already
        // letter r ends just before (r+1)-th '1'; W_r = index of that '1' = t
        // condition uses r = #letters completed = #ones seen so far (each '1' starts a letter)
        // when we see the (r+1)-th '1' at bit-index t: W_r = t, r = ones (letters so far? )
        // careful: letter index r counts completed letters = ones-1 at that moment? 
        // letters: '1' starts letter; letter r completes when next '1' appears.
        // seeing (r+1)-th '1' completes letter r. At that moment ones_seen = r+1, r=ones_seen-1.
        // W_r = t (bits before this '1').
        while(t<maxsteps){
            int bit = v&1;
            if(bit){
                if(ones>=1){ // completing letter r=ones-1? actually letters completed = ones (the '1's seen minus current?)
                    // we just saw a '1' at index t; it completes letter #(ones) [0-based count of prior '1's]
                    // prior '1's = ones (before increment). Letter index r = ones (1-based: the ones-th letter)
                    // W_r = t ; condition t < r*theta with r=ones
                    if((double)t >= (double)ones*theta - 1e-12){ fail=1; break; }
                    surv=t;
                }
                ones++;
                v=(3*v+1)>>1;
            } else { v>>=1; }
            t++;
            if(v==1 && t>4){ /* keep going; cycle tail will fail PSC anyway */ }
        }
        if(!fail) surv=t;
        printf("%llu %ld\n",x,surv);
    }
    return 0;
}
