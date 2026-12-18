// Check profile convergence: compare phi at m~2000 vs m~3000; fit tail ratio.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long double ld;
int main(int argc,char**argv){
    int M=3000;
    ld theta=log2(3.0), gamma=log(2.0)/log(3.0);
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
    // per-m profile snapshots at several m, print phi(d) for d=0..12
    int ms[]={1000,2000,2600,3000};
    printf("d | phi(m=1000) phi(2000) phi(2600) phi(3000)\n");
    for(int d=0;d<=14;d++){
        double vals[4]={0};
        for(int ii=0;ii<4;ii++){
            int m=ms[ii]; ld tot=0;
            for(int r=0;r<=m;r++)tot+=AT(m,r);
            int r=(int)llroundl(gamma*m)+d;
            // sum over r giving this d exactly (rounding may blur; take nearest)
            vals[ii]=(double)(AT(m,r)/tot);
        }
        printf("%+d | %.5f %.5f %.5f %.5f\n",d,vals[0],vals[1],vals[2],vals[3]);
    }
    // tail ratio at m=3000: phi(d+1)/phi(d) for d=8..20
    int m=3000; ld tot=0; for(int r=0;r<=m;r++)tot+=AT(m,r);
    printf("tail ratios m=3000:\n");
    for(int d=6;d<=22;d++){
        int r1=(int)llroundl(gamma*m)+d, r2=r1+1;
        double p1=(double)(AT(m,r1)/tot), p2=(double)(AT(m,r2)/tot);
        printf("  d=%d->%d ratio=%.4f\n",d,d+1,p2/p1);
    }
    return 0;
}
