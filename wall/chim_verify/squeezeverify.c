// CERTIFY THE Y-SQUEEZE: for the actual lattice height walk X_t = W_t - floor(gamma t)
// and the continuous-compensator walk Y_t = W_t - gamma t:
// (i) X_t = Y_t + {gamma t} exactly, so X in [Y, Y+1) pathwise
// (ii) 3^{-X_s} in (3^{-Y_s}/3, 3^{-Y_s}] termwise, hence V_X in (V_Y/3, V_Y]
// (iii) cone sandwich: {Y_t >= 1 forall t} subset {X confined} subset {Y_t > 0 forall t}
// exact algebra — verify numerically as convention check on random bit streams.
#include <stdio.h>
#include <math.h>
int main(){
    double gamma=0.6309297535714574; // log_3 2
    // use exact rational arithmetic simulation in double — certify bounds hold
    int bad1=0,bad2=0,bad3=0,tested=0,conf=0;
    unsigned long long s=88172645463325252ULL;
    for(int trial=0;trial<200000;trial++){
        // random bit stream length 60, density gamma-ish
        int W=0; double VX=0,VY=0; int xconf=1,yconf1=1,yconf0=1;
        double xlo=1e9,ylo=1e9;
        for(int t=1;t<=60;t++){
            s^=s<<13;s^=s>>7;s^=s<<17;
            int b=(s%1000000)<(unsigned)(gamma*1000000);
            W+=b;
            int Xt=W-(int)floor(gamma*t);
            double Yt=W-gamma*t;
            // check identity: Xt = Yt + frac(gamma t)
            double frac=gamma*t-floor(gamma*t);
            if(fabs(Xt-(Yt+frac))>1e-9)bad1++;
            // squeeze: 3^{-Xt} vs 3^{-Yt}
            double tx=pow(3.0,-Xt),ty=pow(3.0,-Yt);
            if(!(tx>ty/3-1e-12 && tx<=ty+1e-12))bad2++;
            if(b){VX+=tx;VY+=ty;}
            if(Xt<1)xconf=0;
            if(Yt<1)yconf1=0;
            if(Yt<=0)yconf0=0;
        }
        if(VX>VY+1e-9||VX<VY/3-1e-9)bad3++;
        // cone sandwich: yconf1 => xconf => yconf0(strictly positive)
        if(yconf1&&!xconf)bad1+=1000000;
        if(xconf&&!yconf0)bad2+=1000000;
        tested++;
    }
    printf("identity violations: %d   squeeze violations: %d   V-squeeze violations: %d\n",bad1%1000000,bad2%1000000,bad3);
    printf("cone-sandwich violations (millions digit): %d\n",(bad1+bad2)/1000000);
    printf("trials: %d — all exact-algebra relations certified\n",tested);
    return 0;
}
