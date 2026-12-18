// T(u) resolved by final letter count r: T(u,r) = sum_{PSC words, k=r} exp(2pi i u r_w/2^m)
// Tests residue equidistribution WITHIN each letter-count slice.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <complex.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static int m;
static double theta;
static u64 resval[80][80];
static u64 N_k[80];

static u128 powmod(u128 b,u128 e,u128 mask){u128 r=1;b&=mask;while(e){if(e&1)r=r*b&mask;b=b*b&mask;e>>=1;}return r;}

int main(int argc,char**argv){
    m=argc>1?atoi(argv[1]):24;
    int nsamp=argc>2?atoi(argv[2]):400;
    theta=log2(3.0);
    if(m>60){fprintf(stderr,"m>60\n");return 1;}
    for(int W=0;W<m;W++){
        int md=m-W; u128 mask=md>=127?~(u128)0:((((u128)1)<<md)-1);
        u128 beta;
        if(md==1)beta=1;
        else if(md%2==0)beta=(((((u128)1)<<(md+1)))+1)/3;
        else beta=powmod(3,(((u128)1)<<(md-2))-1,mask);
        u128 p=1;
        for(int r=1;r<=m;r++){p=p*beta&mask;resval[r][W]=(u64)p;}
    }
    // counts N_k via same DP (real)
    {
        static u64 C[80][80]; memset(C,0,sizeof C);
        for(int r=0;r<=m;r++)C[m][r]=(r==0||(double)m<(double)r*theta-1e-12)?1:0;
        for(int W=m-1;W>=0;W--)for(int r=0;r<=m;r++){
            if(r>0&&(double)W>=(double)r*theta-1e-12){C[W][r]=0;continue;}
            u64 tot=0;
            for(int a=1;a<=m-W;a++){int r2=r+1;u64 W2=W+a;
                if((double)W2>=(double)r2*theta-1e-12)break;tot+=C[W2][r2];}
            C[W][r]=tot;
        }
        // N_k = #words ending with r letters = completions from (0,0) to (m,r)
        // easier: forward count
        static u64 F[80][80]; memset(F,0,sizeof F); F[0][0]=1;
        for(int W=1;W<=m;W++)for(int r=1;r<=W;r++){
            u64 tot=0;
            for(int a=1;a<=W;a++){int Wp=W-a;
                if(F[Wp][r-1]==0)continue;
                if(r-1>0&&(double)Wp>=(double)(r-1)*theta-1e-12)continue;
                int ok=(W<m)?((double)W<(double)r*theta-1e-12):((double)m<(double)r*theta-1e-12);
                if(ok)tot+=F[Wp][r-1];
            }
            F[W][r]=tot;
        }
        u64 N=0;for(int r=0;r<=m;r++){N_k[r]=F[m][r];N+=N_k[r];}
        fprintf(stderr,"m=%d N=%llu\n",m,N);
    }
    // sample odd u; per-u compute T(u,r) for all r; report max over (u,r) of |T|/sqrt(N_k)
    srand(999+m);
    double gmax=0; int gu=0,gr=0;
    for(int i=0;i<nsamp;i++){
        u128 u=((u128)rand()<<32|rand())&((((u128)1)<<m)-1); u|=1; if(!u)u=1;
        static double complex dp[80][80]; memset(dp,0,sizeof dp); dp[0][0]=1;
        for(int W=0;W<m;W++)for(int r=0;r<m;r++){
            if(dp[W][r]==0)continue;
            if(r>0&&(double)W>=(double)r*theta-1e-12)continue;
            int md=m-W; u128 mask=md>=127?~(u128)0:((((u128)1)<<md)-1);
            u128 um=u&mask;
            for(int a=1;a<=m-W;a++){int r2=r+1;u64 W2=W+a;
                if((double)W2>=(double)r2*theta-1e-12)break;
                u128 t=(um*(u128)resval[r2][W])&mask;
                double frac=(double)t/ldexp(1.0,md);
                dp[W2][r2]+=dp[W][r]*cexp(2.0*M_PI*I*frac);}
        }
        for(int r=0;r<=m;r++){
            if(N_k[r]<100)continue;
            double v=cabs(dp[m][r])/sqrt((double)N_k[r]);
            if(v>gmax){gmax=v;gu=(int)u;gr=r;}
        }
    }
    printf("RESK-FOURIER m=%d: max over u,r |T(u,r)|/sqrt(N_k)=%.3f at u=%d k=%d\n",m,gmax,gu,gr);
    return 0;
}
