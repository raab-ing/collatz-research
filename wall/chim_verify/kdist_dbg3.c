#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long double ld;
int main(){
    printf("sizeof(ld)=%zu sizeof(double)=%zu\n",sizeof(ld),sizeof(double));
    int M=6; ld theta=log2(3.0);
    ld *F=calloc((size_t)(M+1)*(M+1),sizeof(ld));
    #define AT(w,r) F[(size_t)(w)*(M+1)+(r)]
    ld P[64]; memset(P,0,sizeof P); P[0]=1.0L;
    printf("P0 after set=%.3f\n",(double)P[0]);
    for(int W=1;W<=M;W++){
        for(int r=1;r<=W;r++){
            if((ld)W >= (ld)r*theta-1e-18L){AT(W,r)=0;continue;}
            AT(W,r)=P[r-1];
        }
        for(int r=1;r<=W;r++)P[r]+=AT(W,r);
    }
    printf("F11=%.3f F22=%.3f F33=%.3f\n",(double)AT(1,1),(double)AT(2,2),(double)AT(3,3));
    return 0;
}
