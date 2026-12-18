// F[W][r] = #PSC words of weight W with r letters.
// F[W][r] = [W < r*theta] * sum_{a>=1} F[W-a][r-1]  ==  [W<r*theta] * P[r-1]
// where P[r] = sum_{W'<=W-1} F[W'][r]. O(M^2) DP.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long double ld;
int main(int argc,char**argv){
    int M=argc>1?atoi(argv[1]):2000;
    int W0=argc>2?atoi(argv[2]):10;
    ld theta=log2(3.0);
    ld *G=malloc((size_t)(M+1)*(M+1)*sizeof(ld));
    if(!G){fprintf(stderr,"alloc fail\n");return 1;}
    #define AT(w,r) G[(size_t)(w)*(M+1)+(r)]
    static ld P[5005]; memset(P,0,sizeof P); P[0]=1.0L;
    for(int W=1;W<=M;W++){
        for(int r=1;r<=W;r++){
            if((ld)W >= (ld)r*theta-1e-18L){AT(W,r)=0;continue;}
            AT(W,r)=P[r-1];
        }
        for(int r=1;r<=W;r++)P[r]+=AT(W,r);
    }
    ld N30=0; for(int r=0;r<=30;r++)N30+=AT(30,r);
    fprintf(stderr,"check N(30)=%.0f (expect 12771274)\n",(double)N30);
    ld prevN=0; static ld prevF[5005];
    for(int m=W0;m<=M;m++){
        ld N=0; for(int r=0;r<=m;r++)N+=AT(m,r);
        ld lo=(m-1)/theta, hi=m/theta; int kstar=-1;
        for(int k=(int)floorl(lo)+1;k<=(int)ceill(hi);k++) if((ld)k>lo && (ld)k<=hi) kstar=k;
        if(m>W0){
            ld Ak=(kstar>=0)?prevF[kstar]:0;
            ld d=Ak/prevN;
            printf("%d %d %.8f %.8f\n",m,kstar,(double)d,log2((double)(N/prevN)));
        }
        for(int r=0;r<=m;r++) prevF[r]=AT(m,r);
        prevN=N;
    }
    return 0;
}
