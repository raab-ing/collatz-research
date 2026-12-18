// letter-count distribution shape at large m: mean, std, k* position, pmf(k*)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long double ld;
int main(int argc,char**argv){
    int M=argc>1?atoi(argv[1]):500;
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
    for(int m=200;m<=M;m+=200){
        ld N=0,mu=0,var=0;
        for(int r=0;r<=m;r++){ld v=AT(m,r);N+=v;mu+=r*v;}
        mu/=N;
        for(int r=0;r<=m;r++){ld v=AT(m,r);var+=(r-mu)*(r-mu)*v;}
        var/=N; ld sd=sqrtl(var);
        ld lo=(m-1)/theta,hi=m/theta;int kstar=-1;
        for(int k=(int)floorl(lo)+1;k<=(int)ceill(hi);k++)if((ld)k>lo&&(ld)k<=hi)kstar=k;
        ld d = kstar>0? AT(m-1,kstar)/({ld s=0;for(int r=0;r<m;r++)s+=AT(m-1,r);s;}):0;
        // z-score of k* under this dist (approx, using m-1 dist mean~mu*(m-1)/m)
        printf("m=%4d N~2^%.1f mu=%.2f sd=%.2f k*=%d z=%.2f d*=%.4f\n",
               m,log2((double)N)/1.0, (double)mu,(double)sd,kstar,
               kstar>0?(double)((kstar-mu)/sd):-9,(double)d);
    }
    return 0;
}
