#include <stdio.h>
#include <math.h>
typedef long double ld;
int main(){
    printf("log2l(3)=%.5Lf log2(3)=%.5f log(3)/log(2)=%.5Lf\n",log2l(3.0L),log2(3.0),logl(3.0L)/logl(2.0L));
    return 0;
}
