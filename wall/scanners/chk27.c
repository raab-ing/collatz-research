#include <stdio.h>
typedef unsigned long long u64;
static u64 T(u64 v){return (v&1)?(3*v+1)/2:v/2;}
int main(){
    u64 v=27; int W=0,bad=0; double g=0.6309297535714574; int tau=-1;
    for(int t=1;t<=200;t++){int p=v&1;W+=p;v=T(v);
        int fl=(int)(g*t+1e-9);
        if(W<fl+1){tau=t;break;}}
    printf("tau(27) first violation at t=%d (W=%d)\n",tau,W);
    return 0;
}
