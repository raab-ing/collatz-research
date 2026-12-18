// Verify recursion N(m)=2N(m-1)-A(m-1,k*) and track defect fraction vs m
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64;
typedef long double ld;
static ld theta;
static u64 F[305][305];
int main(int argc,char**argv){
    int m0=argc>1?atoi(argv[1]):10, m1=argc>2?atoi(argv[2]):80;
    theta=log2l(3.0L);
    static u64 saved[305]; u64 savedN=0; int have=0;
    for(int m=m0;m<=m1;m++){
        memset(F,0,sizeof F);
        F[0][0]=1;
        for(int W=1;W<=m;W++)for(int r=1;r<=m;r++){
            u64 tot=0;
            for(int a=1;a<=W;a++){int Wp=W-a;
                if(F[Wp][r-1]==0)continue;
                if(r-1>0 && (ld)Wp >= (ld)(r-1)*theta-1e-18L) continue;
                int ok = (W<m)? ((ld)W<(ld)r*theta-1e-18L) : ((ld)m<(ld)r*theta-1e-18L);
                if(ok) tot+=F[Wp][r-1];
            }
            F[W][r]=tot;
        }
        u64 N=0; for(int r=0;r<=m;r++)N+=F[m][r];
        // kstar(m): integer in ((m-1)/theta, m/theta]
        ld lo=(m-1)/theta, hi=m/theta; int kstar=-1;
        for(int k=(int)floorl(lo)+1;k<=(int)ceill(hi);k++) if((ld)k>lo && (ld)k<=hi) kstar=k;
        if(have){
            u64 Ak = (kstar>=0)? saved[kstar] : 0;
            u64 pred = 2*savedN - Ak;
            int ok = (pred==N);
            double frac = Ak? (double)Ak/(double)savedN : 0.0;
            printf("m=%3d N=%llu 2Nprev-Ak*=%llu %s k*=%2d A(k*)/Nprev=%.5f ratio=%.5f\n",
                   m,N,pred,ok?"OK":"FAIL",kstar,frac,(double)N/(double)savedN);
        } else printf("m=%3d N=%llu (base)\n",m,N);
        for(int r=0;r<=m;r++) saved[r]=F[m][r];
        savedN=N; have=1;
        fflush(stdout);
    }
    return 0;
}
