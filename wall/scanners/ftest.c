#include <stdio.h>
#include <math.h>
#include <fenv.h>
int main(void){
    volatile double one=1.0, three=3.0;
    fesetround(FE_DOWNWARD); double a=one/three;
    fesetround(FE_UPWARD);   double b=one/three;
    fesetround(FE_TONEAREST);
    printf("lo %.17g hi %.17g nearest %.17g\n", a, b, one/three);
    if(a<b && a<=one/three && b>=one/three) printf("FENV OK\n");
    else printf("FENV BROKEN\n");
    return 0;
}
