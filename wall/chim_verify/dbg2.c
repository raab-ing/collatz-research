#include <stdio.h>
#include <math.h>
typedef long double ld;
int main(){
    ld theta=log2l(3.0L);
    printf("theta=%.10Lf\n",theta);
    ld P[64]={0}; P[0]=1;
    int M=6;
    ld F[8][8]={0};
    for(int W=1;W<=M;W++){
        for(int r=1;r<=W;r++){
            if((ld)W >= (ld)r*theta-1e-18L){F[W][r]=0;continue;}
            F[W][r]=P[r-1];
        }
        for(int r=1;r<=W;r++)P[r]+=F[W][r];
        printf("after W=%d: P[0..3]=%.1Lf %.1Lf %.1Lf %.1Lf\n",W,P[0],P[1],P[2],P[3]);
    }
    for(int W=1;W<=6;W++){for(int r=1;r<=W;r++)printf("F[%d][%d]=%.1Lf ",W,r,F[W][r]);printf("\n");}
    return 0;
}
