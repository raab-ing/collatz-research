// d_m = A(m-1,k*)/N(m-1) trend to large m -- long double counts
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long double ld;
static ld theta;
static ld F[305][305];
int main(int argc,char**argv){
    int m0=argc>1?atoi(argv[1]):10, m1=argc>2?atoi(argv[2]):200;
    theta=log2(3.0);
    static ld saved[305]; ld savedN=0; int have=0;
    for(int m=m0;m<=m1;m++){
        memset(F,0,sizeof F);
        F[0][0]=1;
        for(int W=1;W<=m;W++)for(int r=1;r<=m;r++){
            ld tot=0;
            for(int a=1;a<=W;a++){int Wp=W-a;
                if(F[Wp][r-1]==0)continue;
                if(r-1>0 && Wp >= (ld)(r-1)*theta-1e-18L) continue;
                int ok = (W<m)? (W < r*theta-1e-18L) : (m < r*theta-1e-18L);
                // careful: W,r ints; compare in ld
                ok = (W<m)? ((ld)W<(ld)r*theta-1e-18L) : ((ld)m<(ld)r*theta-1e-18L);
                if(ok) tot+=F[Wp][r-1];
            }
            F[W][r]=tot;
        }
        ld N=0; for(int r=0;r<=m;r++)N+=F[m][r];
        ld lo=(m-1)/theta, hi=m/theta; int kstar=-1;
        for(int k=(int)floorl(lo)+1;k<=(int)ceill(hi);k++) if((ld)k>lo && (ld)k<=hi) kstar=k;
        if(have){
            ld Ak = (kstar>=0)? saved[kstar] : 0;
            ld frac = Ak/savedN;
            ld ratio = N/savedN;
            // print compact: m, has_k*, d_m, log2 ratio
            printf("%d %d %.6f %.6f\n",m,(kstar>=0)?1:0,(double)frac,log2((double)ratio));
        }
        for(int r=0;r<=m;r++) saved[r]=F[m][r];
        savedN=N; have=1;
    }
    return 0;
}
