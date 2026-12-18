// Confirm: max height = (1-gamma)*B achieved by all-ones path?
// E_t for all-ones: o_t=t, E_t = t - floor(gamma t) ~ (1-gamma) t = 0.369t
// Check: does any OTHER path exceed (1-gamma)B? Max possible E_t <= t - floor(gamma t).
// At t=B: E_B <= B - floor(gamma B). For B=300: 300-floor(189.27)=300-189=111 = maxmx!
#include <stdio.h>
#include <math.h>
int main(){
    double gamma=log(2.0)/log(3.0);
    for(int B=100;B<=600;B+=100){
        int emax=B-(int)floor(gamma*B); // all-ones final height
        printf("B=%d  all-ones E_B=%d  (1-gamma)B=%.2f  ratio=%.4f\n",B,emax,(1-gamma)*B,(double)emax/B);
    }
    return 0;
}
