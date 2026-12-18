#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long double ld;
int main(){
    int M=40; ld theta=log2(3.0);
    ld *F=calloc((size_t)(M+1)*(M+1),sizeof(ld));
    #define AT(w,r) F[(size_t)(w)*(M+1)+(r)]
    static ld P[5000]; memset(P,0,sizeof P); P[0]=1;
    for(int W=1;W<=M;W++){
        for(int r=1;r<=W;r++){
            if((ld)W >= (ld)r*theta-1e-18L){AT(W,r)=0;continue;}
            AT(W,r)=P[r-1];
        }
        for(int r=1;r<=W;r++)P[r]+=AT(W,r);
    }
    printf("F[1][1]=%.1Lf F[2][2]=%.1Lf F[11][7]=%.1Lf\n",AT(1,1),AT(2,2),AT(11,7));
    ld N=0;for(int r=0;r<=30;r++)N+=AT(30,r);
    printf("N(30)=%.0Lf\n",N);
    return 0;
}
