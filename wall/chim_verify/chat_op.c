// chat_op.c — build transfer matrix M_t on (m,S) states, compute top eigenvalues
// State index: (m,S) -> id. Transitions (m,S)->(m+1,S+a), a>=2, S+a<=A
// weight = omega^{t * 3^S * Hhat(a;m,S) mod 3^A}
// For tails: also "absorption" — but for spectral analysis use the transient matrix.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
static u128 powmod(u128 b,u64 e,u128 m){u128 r=1%m;b%=m;while(e){if(e&1)r=(u128)((r*b)%m);b=(u128)((b*b)%m);e>>=1;}return r;}
static u128 invmod(u128 a,u128 m){__int128 t=0,nt=1,r=m,nr=a%m;while(nr){__int128 q=r/nr,tmp;tmp=t-q*nt;t=nt;nt=tmp;tmp=r-q*nr;r=nr;nr=tmp;}if(t<0)t+=m;return(u128)t;}
static int A; static u128 MOD;
static u128 P3[128],T2[512],TI2[512],T3[128];
static inline u128 Hhat(int a,int m,int S){
    u128 num=(T3[a]>=T2[a]?T3[a]-T2[a]:MOD+T3[a]-T2[a]);
    return (u128)((num*TI2[m+1+a+S])%MOD);
}
int main(int argc,char**argv){
    A=atoi(argv[1]); int t=atoi(argv[2]);
    MOD=1;for(int i=0;i<A;i++)MOD*=3;
    P3[0]=1;for(int i=1;i<128;i++)P3[i]=(u128)((P3[i-1]*3)%MOD);
    T2[0]=1;for(int i=1;i<512;i++)T2[i]=(u128)((T2[i-1]*2)%MOD);
    TI2[0]=1;for(int i=1;i<512;i++)TI2[i]=invmod(T2[i],MOD);
    T3[0]=1;for(int i=1;i<128;i++)T3[i]=(u128)((T3[i-1]*3)%MOD);
    // states: m=1..A/2, S=2..A  -> but transitions need S<=A-a; include all, dead-ends just don't transition
    int MMAX=A/2+1, SMAX=A;
    int NS=(MMAX+2)*(SMAX+1);
    double complex *M=calloc(NS*NS,sizeof(double complex));
    long double invMOD=1.0L/(long double)MOD;
    for(int m=1;m<MMAX;m++)for(int S=2;S<=SMAX;S++){
        int id=m*(SMAX+1)+S;
        for(int a=2;S+a<=SMAX;a++){
            u128 h=Hhat(a,m,S);
            u128 e=(u128)((P3[S]*h)%MOD);
            e=(u128)(((u128)t*(u64)e)%MOD);
            double ang=(double)(2.0L*acosl(-1.0L)*(long double)e*invMOD);
            int id2=(m+1)*(SMAX+1)+S+a;
            M[id2*NS+id]+=cexp(I*ang); // column-stochastic convention: M[to][from]
        }
    }
    // power iteration for top eigenvalue (complex) -- use many random starts? just do power iter on M
    // For non-normal matrices power iter may fail; do it anyway + print |lambda| estimates
    srand(12345);
    double complex *v=malloc(sizeof(double complex)*NS),*w=malloc(sizeof(double complex)*NS);
    for(int i=0;i<NS;i++)v[i]=cexp(I*2*acosl(-1.0L)*rand()/RAND_MAX);
    double complex lam=0;
    for(int it=0;it<20000;it++){
        // w = M v
        for(int i=0;i<NS;i++){double complex s=0;for(int j=0;j<NS;j++)s+=M[i*NS+j]*v[j];w[i]=s;}
        // normalize
        double nrm=0;for(int i=0;i<NS;i++)nrm+=cabs(w[i])*cabs(w[i]);nrm=sqrt(nrm);
        for(int i=0;i<NS;i++)w[i]/=nrm;
        // rayleigh quotient lam = <w,Mw>/<w,w> approx via <v_prev,M v_prev>
        // simpler: lam ~ componentwise ratio where |v| large
        double complex num=0,den=0;
        for(int i=0;i<NS;i++){num+=conj(v[i])*w[i];den+=conj(v[i])*v[i];}
        lam=num/den;
        double complex *tmp=v;v=w;w=tmp;
    }
    printf("A=%d t=%d NS=%d top|lambda|~%.4f lambda~%.4f%+.4fi\n",A,t,NS,cabs(lam),creal(lam),cimag(lam));
    return 0;
}
