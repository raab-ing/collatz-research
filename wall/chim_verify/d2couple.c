// D2 timing-coupling test: at dangerous floor configurations in REAL orbit words
// (unconditioned), is the survival bit correlated with noise level or timing?
// enumerate seeds, run orbits, at each floor-grazing config record noise + bit
#include <stdio.h>
#include <math.h>
// table: noise band x bit -> count at dangerous configs that the word SURVIVES (bit avoids death)
// vs raw bit distribution. use seeds 3..200000 odd, follow orbit confined-height process
static double gam=0.6309297535714574;
int main(){
    // noise bands: <1, 1-2, 2-3, >3 bits ; count bit==1 vs bit==0 at danger configs
    long long ones[4]={0},zeros[4]={0};
    long long total_danger=0;
    for(long long seed=3;seed<200000;seed+=2){
        long long x=seed;
        double noise=0; int W=0;
        for(int t=1;t<=400;t++){
            int b=x&1;
            W+=b;
            noise = b? (3*noise+1)/2 : noise/2;
            int fl=(int)(gam*t+1e-9);
            int flnext=(int)(gam*(t+1)+1e-9);
            int X=W-fl;
            if(X<1)break;
            // dangerous config: X==1, floor rising next step, current bit about to be emitted
            // (death = bit 0 at rising floor with E=1 drops height below floor)
            if(X==1 && flnext>fl){
                double lg = noise>0? log2(noise):0;
                int band = lg<1?0: lg<2?1: lg<3?2:3;
                total_danger++;
                // the NEXT bit decides survival
                long long xn = b? (3*x+1)/2 : x/2;
                int nb = xn&1;
                if(nb)ones[band]++; else zeros[band]++;
            }
            x = b? (3*x+1)/2 : x/2;
            if(x==1)break;
        }
    }
    printf("danger configs total=%lld\n",total_danger);
    printf("noise-band  bit1frac  count   (0.5 = no coupling)\n");
    for(int i=0;i<4;i++){
        long long tot=ones[i]+zeros[i];
        if(tot)printf("  band%d     %.4f   %lld\n",i,(double)ones[i]/tot,tot);
    }
    return 0;
}
