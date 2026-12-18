// verify: at floor times t, (1/2)S < n_t < (9/2)S exactly,
// where S = sum over odd positions s<=t of 3^{-X_s}
// derivation: contribution of odd position s to noise is
// (1/2)3^{W_t-W_s}2^{-(t-s)}; at floor X_t=1 and 3^gamma=2 exactly =>
// n_t = (3/2)3^{-{gamma t}} sum_{s odd} 3^{{gamma s}} 3^{-X_s}
#include <stdio.h>
#include <math.h>
static double gam=0.6309297535714574;
int main(){
    // test on pseudo-random confined words + champions words via simulation:
    // build a few confined words directly and compare exact noise vs sum
    // use exact rational-ish arithmetic in double: fine for verification
    int fails=0,tests=0;
    double worstratio_lo=1e9,worstratio_hi=0;
    // enumerate length 20 confined words
    int N=20;
    long long total=1LL<<N;
    for(long long m=0;m<total;m++){
        int W=0; double n=0; int ok=1; double S=0;
        int floorhits=0;
        double noiseatfloor=0,Satfloor=0,phase=0;
        for(int t=1;t<=N;t++){
            int b=(m>>(N-t))&1;
            W+=b;
            n = b? (3*n+1)/2 : n/2;
            int fl=(int)(gam*t+1e-9);
            int X=W-fl;
            if(X<1){ok=0;break;}
            if(b) S+=pow(3.0,-X)*pow(3.0,(gam*t-floor(gam*t)));
            if(X==1){ // floor time (approximately grazing)
                noiseatfloor=n; Satfloor=S;
                phase=pow(3.0,-(gam*t-floor(gam*t)));
            }
        }
        if(!ok)continue;
        if(noiseatfloor>0){
            tests++;
            double pred=1.5*phase*Satfloor;
            double ratio=noiseatfloor/pred;
            if(ratio<worstratio_lo)worstratio_lo=ratio;
            if(ratio>worstratio_hi)worstratio_hi=ratio;
            if(fabs(ratio-1.0)>1e-9)fails++;
        }
    }
    printf("exact identity n_t = (3/2)3^{-{gt}} sum 3^{{gs}}3^{-X_s}: ");
    printf("tests=%d fails=%d ratio range [%.12f, %.12f]\n",tests,fails,worstratio_lo,worstratio_hi);
    return 0;
}
