#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long double ld;
static ld theta;
int main(){
    int M=15; theta=log2l(3.0L);
    ld *F=calloc((size_t)(M+1)*(M+1),sizeof(ld));
    #define AT(w,r) F[(size_t)(w)*(M+1)+(r)]
    static ld P[64]; memset(P,0,sizeof P); P[0]=1;
    for(int W=1;W<=M;W++){
        for(int r=1;r<=W;r++){
            if((ld)W >= (ld)r*theta-1e-18L){AT(W,r)=0;continue;}
            AT(W,r)=P[r-1];
        }
        for(int r=1;r<=W;r++)P[r]+=AT(W,r);
    }
    for(int W=1;W<=12;W++){printf("W=%2d:",W);for(int r=1;r<=W;r++)if(AT(W,r)!=0)printf(" r%d=%.0Lf",r,AT(W,r));printf("\n");}
    return 0;
}
