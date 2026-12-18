// floor-time noise tail, uncensored, in the tilted meander ensemble.
// noise-at-floor = (3/2)3^{-{gt}} sum 3^{{gs}}3^{-X_s} — compute directly via recurrence.
// ALSO: floor-contact count distribution (the min_r/coin-flip connection).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static unsigned long long rngstate=88172645463325252ULL;
static inline unsigned long long xr(){ rngstate^=rngstate<<13;rngstate^=rngstate>>7;rngstate^=rngstate<<17; return rngstate;}
static inline double rnd(){ return (xr()>>11)*(1.0/9007199254740992.0); }
int main(int argc,char**argv){
    int T=atoi(argv[1]); long long trials=atoll(argv[2]);
    static long long nh[80]={0}; // noise-at-floor histogram, bins of 0.5 units
    long long nfloortot=0;
    long long acc=0;
    double sumcontacts=0; long long ncont=0;
    double sumsq=0;
    for(long long tr=0;tr<trials;tr++){
        int W=0,alive=1;
        double noise=0;
        int contacts=0;
        for(int t=1;t<=T;t++){
            int b = rnd()<gam ?1:0;
            W+=b;
            noise = b? (3*noise+1)/2 : noise/2;
            int fl=(int)(gam*t+1e-9);
            int X=W-fl;
            if(X<1){alive=0;break;}
            if(X==1){
                nfloortot++;
                int bin=(int)(noise*2); if(bin>79)bin=79;
                nh[bin]++;
                if(t>T/2){contacts++;} // stationary-ish window count
            }
        }
        if(alive){acc++; sumcontacts+=contacts; ncont++; sumsq+=contacts*contacts;}
    }
    printf("T=%d acc=%lld floor-events=%lld\n",T,acc,nfloortot);
    printf("contacts in second half (survivors): mean=%.2f over %d steps => rate %.4f/step\n",
        sumcontacts/ncont,T/2,sumcontacts/ncont/(T/2));
    printf("noise-at-floor tail:\n z     P(n>z)     log2(1/P)   increment\n");
    double prev=0;
    for(int z=1;z<=16;z++){
        long long c2=0;
        for(int i=z*2;i<80;i++)c2+=nh[i];
        if(c2>3){
            double p=(double)c2/nfloortot;
            double lg=log2(1/p);
            printf(" %2d   %.3e   %7.2f    %s\n",z,p,lg,prev?({char bf[16];snprintf(bf,16,"+%.2f",lg-prev);bf;}):"");
            prev=lg;
        }
    }
    return 0;
}
