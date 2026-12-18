#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long double ld;
int main(){
    int M=5; ld theta=log2(3.0);
    printf("theta=%.10f\n",(double)theta);
    ld *F=calloc((size_t)(M+1)*(M+1),sizeof(ld));
    #define AT(w,r) F[(size_t)(w)*(M+1)+(r)]
    ld P[64]; memset(P,0,sizeof P); P[0]=1;
    printf("P[0]=%.1Lf before\n",P[0]);
    for(int W=1;W<=M;W++){
        for(int r=1;r<=W;r++){
            ld cond=(ld)W - (ld)r*theta;
            if(W<=2)printf("W=%d r=%d cond=%.3f take=%d\n",W,r,(double)cond,cond>=-1e-18L?0:1);
            if(cond >= -1e-18L){AT(W,r)=0;continue;}
            AT(W,r)=P[r-1];
        }
        for(int r=1;r<=W;r++)P[r]+=AT(W,r);
    }
    printf("F[1][1]=%.1Lf F[2][2]=%.1Lf P1=%.1Lf\n",AT(1,1),AT(2,2),P[1]);
    return 0;
}
