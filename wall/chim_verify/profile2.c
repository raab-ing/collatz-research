// Stationary letter-count profile + precise beta, reusing verified kdist_all DP.
// F[W][r] = [W<r*theta] * sum_{W'<=W-1} F[W'][r-1]; N(m)=sum_r F[m][r].
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long double ld;
int main(int argc,char**argv){
    int M=argc>1?atoi(argv[1]):3000;
    ld theta=log2(3.0), gamma=log(2.0)/log(3.0);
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
    // 1) precise beta: product of log2(N(m)/N(m-1)) over tail, plus beta via k* formula
    ld sumlog=0; int cnt=0; ld betaK=0; int kc=0;
    ld prevN=0;
    // need N(m) for all m: store
    ld *Nm=malloc((M+1)*sizeof(ld));
    for(int m=1;m<=M;m++){ld t=0;for(int r=0;r<=m;r++)t+=AT(m,r);Nm[m]=t;}
    for(int m=500;m<=M;m++){
        sumlog+=log2l(Nm[m]/Nm[m-1]); cnt++;
        // k* present?
        ld lo=(m-1)/theta, hi=m/theta; int kstar=-1;
        for(int k=(int)floorl(lo)+1;k<=(int)ceill(hi);k++) if((ld)k>lo&&(ld)k<=hi)kstar=k;
        if(kstar>=0){ ld d=AT(m-1,kstar)/Nm[m-1]; betaK+=log2l(2.0L-d); kc++; }
        else betaK+=1.0L; // ratio exactly 2 -> log2=1
    }
    printf("beta_emp=%.6f  beta_recursion=%.6f (over m=500..%d)\n",
        (double)(sumlog/cnt), (double)(betaK/cnt), M);
    // 2) stationary profile phi(d): pool p_m(k) for large m, d=k-gamma*m (round to nearest int offset)
    // use m in [M-500,M], align by d=k-round(gamma*m)
    int W2=40;
    double *prof=calloc(2*W2+1,sizeof(double));
    int used=0;
    for(int m=M-400;m<=M;m++){
        ld tot=Nm[m]; if(tot<=0)continue;
        int kc0=(int)llroundl(gamma*m);
        for(int r=0;r<=m;r++){
            ld p=AT(m,r)/tot; if(p<1e-12L)continue;
            int d=(int)llroundl((ld)r-gamma*m);
            if(d>=-W2&&d<=W2) prof[d+W2]+=(double)p;
        }
        used++;
    }
    printf("profile (avg over %d m's, d=k-gamma*m):\n",used);
    for(int d=-W2;d<=W2;d++){
        double v=prof[d+W2]/used;
        if(v>1e-7) printf("  d=%+d phi=%.5f\n",d,v);
    }
    // 3) d* = pmf at k* offset: for each m compute d=k*-gamma*(m-1) distribution
    printf("k* offset stats (m-1 scale):\n");
    double osum=0; int oc=0; double omin=1e9,omax=-1e9;
    for(int m=500;m<=M;m++){
        ld lo=(m-1)/theta, hi=m/theta; int kstar=-1;
        for(int k=(int)floorl(lo)+1;k<=(int)ceill(hi);k++) if((ld)k>lo&&(ld)k<=hi)kstar=k;
        if(kstar<0)continue;
        double off=kstar-gamma*(m-1);
        osum+=off;oc++;if(off<omin)omin=off;if(off>omax)omax=off;
    }
    printf("  mean offset=%.3f range [%.2f,%.2f] over %d\n",osum/oc,omin,omax,oc);
    return 0;
}
