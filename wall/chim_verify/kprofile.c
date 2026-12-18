// letter-count profile pi(j) = A(m, mu+j)/N(m) at large m -- does it converge?
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long double ld;
int main(int argc,char**argv){
    int M=argc>1?atoi(argv[1]):2500;
    ld theta=log2(3.0);
    ld *G=malloc((size_t)(M+1)*(M+1)*sizeof(ld));
    #define AT(w,r) G[(size_t)(w)*(M+1)+(r)]
    static ld P[5005]; memset(P,0,sizeof P); P[0]=1.0L;
    for(int W=1;W<=M;W++){
        for(int r=1;r<=W;r++){
            if((ld)W >= (ld)r*theta-1e-18L){AT(W,r)=0;continue;}
            AT(W,r)=P[r-1];
        }
        for(int r=1;r<=W;r++)P[r]+=AT(W,r);
    }
    // profile at m=M and m=M-500, centered at rounded mean
    for(int m=M-500;m<=M;m+=500){
        ld N=0,mu=0;
        for(int r=0;r<=m;r++){ld v=AT(m,r);N+=v;mu+=r*v;}
        mu/=N; int muc=(int)floorl(mu+0.5L);
        printf("m=%d mu=%.3f profile around mu:\n",m,(double)mu);
        for(int j=-8;j<=8;j++){
            int r=muc+j; if(r<0||r>m)continue;
            printf("  j=%+d pmf=%.5f\n",j,(double)(AT(m,r)/N));
        }
    }
    // k* position relative to muc over last 200 m: print d_m sequence compactly
    printf("d_m tail (m, k*, d):\n");
    ld prevN=0; static ld prevF[5005];
    // rebuild prevF walk -- we only have table; compute N(m-1) on the fly
    for(int m=M-60;m<=M;m++){
        ld N=0;for(int r=0;r<m;r++)N+=AT(m-1,r);
        ld lo=(m-1)/theta,hi=m/theta;int kstar=-1;
        for(int k=(int)floorl(lo)+1;k<=(int)ceill(hi);k++)if((ld)k>lo&&(ld)k<=hi)kstar=k;
        ld d=kstar>0?AT(m-1,kstar)/N:0;
        printf("%d:%d:%.3f ",m,kstar,(double)d);
    }
    printf("\n");
    return 0;
}
