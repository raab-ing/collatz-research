// CERTIFY THE EXACT CONE IDENTITY: {X_t >= 1 forall t} = {Y_t > 0 forall t}
// X_t >= 1 <=> W_t >= floor(gamma t)+1 = ceil(gamma t) <=> W_t > gamma t (integer W, gamma t noninteger)
// exhaustive over all bit words of length up to 22 — exact, no sampling.
#include <stdio.h>
#include <math.h>
int main(){
    double gamma=0.6309297535714574;
    long long bad=0,tested=0;
    for(int len=1;len<=22;len++){
        for(long long w=0;w<(1LL<<len);w++){
            int W=0; int xconf=1,ypos=1;
            for(int t=1;t<=len;t++){
                int b=(w>>(len-t))&1;
                W+=b;
                int Xt=W-(int)floor(gamma*t+1e-12);
                double Yt=W-gamma*t;
                if(Xt<1)xconf=0;
                if(Yt<=0)ypos=0;
            }
            if(xconf!=ypos)bad++;
            tested++;
        }
    }
    printf("words tested: %lld   cone-identity violations: %lld\n",tested,bad);
    printf("%s\n",bad==0?"CONE IDENTITY EXACT — measure comparison step EVAPORATES":"MISMATCH — investigate");
    return 0;
}
