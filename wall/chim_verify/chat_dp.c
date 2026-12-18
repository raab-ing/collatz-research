// chat_dp.c — exact S(t)=sum_compositions omega^{t*Chat mod 3^A} via (m,S) DP
// A<=40 (3^A<2^64 so t*X fits u128). Modes t in [tlo,thi].
// ensemble: ALL compositions into parts>=2 with sum<=A  (tails at modulus 3^A)
//   -> matches chat_fourier T=A. For exact-sum-A slice, see output option.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
static u128 powmod(u128 b,u64 e,u128 m){u128 r=1%m;b%=m;while(e){if(e&1)r=(u128)((r*b)%m);b=(u128)((b*b)%m);e>>=1;}return r;}
static u128 invmod(u128 a,u128 m){__int128 t=0,nt=1,r=m,nr=a%m;while(nr){__int128 q=r/nr,tmp;tmp=t-q*nt;t=nt;nt=tmp;tmp=r-q*nr;r=nr;nr=tmp;}if(t<0)t+=m;return(u128)t;}
static int A,EXACT; static u128 MOD;
static u128 P3[128],T2[512],TI2[512],T3[128];
static double complex *F,*F2;
static int MMAX;
static inline u128 Hhat(int a,int m,int S){
    u128 num=(T3[a]>=T2[a]?T3[a]-T2[a]:MOD+T3[a]-T2[a]);
    return (u128)((num*TI2[m+1+a+S])%MOD);
}
static inline u128 Chat1(int a){
    u128 num=(T3[a]>=T2[a]?T3[a]-T2[a]:MOD+T3[a]-T2[a]);
    return (u128)((num*TI2[1+a])%MOD);
}
int main(int argc,char**argv){
    A=atoi(argv[1]); int tlo=atoi(argv[2]),thi=atoi(argv[3]);
    EXACT = argc>4? atoi(argv[4]) : 0; // 1 => only sum==A slice
    MOD=1; for(int i=0;i<A;i++)MOD*=3;
    P3[0]=1;for(int i=1;i<128;i++)P3[i]=(u128)((P3[i-1]*3)%MOD);
    T2[0]=1;for(int i=1;i<512;i++)T2[i]=(u128)((T2[i-1]*2)%MOD);
    TI2[0]=1;for(int i=1;i<512;i++)TI2[i]=invmod(T2[i],MOD);
    T3[0]=1;for(int i=1;i<128;i++)T3[i]=(u128)((T3[i-1]*3)%MOD);
    MMAX=A/2+2;
    F=malloc(sizeof(double complex)*MMAX*(A+1));
    F2=malloc(sizeof(double complex)*MMAX*(A+1));
    // precompute per-(a,m,S) the value Y = 3^S*Hhat mod MOD as u64 (fits since MOD<2^64 for A<=40)
    // and Chat1 values
    u64 *Y = malloc(sizeof(u64)*130*70*45); // [a][m][S] -> index ((a*70+m)*45+S)  S<=44? need A<=44 -> use 48
    // simpler: compute on the fly inside t-loop is too slow; precompute Hhat table H[a][m][S]
    u128 *HH = malloc(sizeof(u128)*130*70*50);
    for(int a=2;a<=A;a++)for(int m=1;m<=MMAX;m++)for(int S=2;S<=A;S++)
        HH[((a*70+m)*50+S)] = Hhat(a,m,S);
    u128 *C1 = malloc(sizeof(u128)*130);
    for(int a=2;a<=A;a++) C1[a]=Chat1(a);
    // per-mode loop
    for(int t=tlo;t<=thi;t++){
        memset(F,0,sizeof(double complex)*MMAX*(A+1));
        long double invMOD = 1.0L/(long double)MOD;
        // init single-element tails: F[1][a] = omega^{t*C1[a]}
        for(int a=2;a<=A;a++){
            u128 e = (u128)(((u128)t*(u64)C1[a])%MOD); // t*C1 < MOD^2 < 2^128 OK for A<=40
            double ang = (double)(2.0L*acosl(-1.0L)*(long double)e*invMOD);
            F[1*(A+1)+a] = cexp(I*ang);
        }
        // DP over m increasing; S increasing naturally
        for(int m=1;m<MMAX;m++){
            for(int S=2;S<=A;S++){
                double complex f = F[m*(A+1)+S];
                if(f==0.0) continue;
                // prepend a>=2 with S+a<=A
                for(int a=2;S+a<=A;a++){
                    u128 h = HH[((a*70+m)*50+S)];
                    u128 e = (u128)((P3[S]*h)%MOD);
                    e = (u128)(((u128)t*(u64)e)%MOD);
                    double ang=(double)(2.0L*acosl(-1.0L)*(long double)e*invMOD);
                    F[(m+1)*(A+1)+S+a] += f*cexp(I*ang);
                }
            }
        }
        // answer
        double complex sum=0;
        if(EXACT){ for(int m=1;m<MMAX;m++) sum+=F[m*(A+1)+A]; }
        else { for(int m=1;m<MMAX;m++)for(int S=2;S<=A;S++)sum+=F[m*(A+1)+S]; }
        // N = number of compositions (unweighted count) -- compute separately t=0? approximate via known count or compute
        printf("t=%d  |S(t)|=%.3Lf  S=%.3Lf%+.3Lfi\n",t,cabs(sum),creal(sum),cimag(sum));
        fflush(stdout);
    }
    return 0;
}
