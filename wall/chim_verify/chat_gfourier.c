// Fourier transform of the clean spill window-sum G(w) = sum_r h_r(t_r)
// h_r = (beta^r >> (t_r + c)) mod 2^{s-c},  t_r = m - W_{r-1}, beta = 3^{-1} mod 2^{m+s}
// DP over (W,r) states -- exact, no enumeration. Tests equidistribution of spill bits [c,s).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <complex.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static int m,s,c,M2;         // M2 = s-c bits of G
static double theta;
static u128 MASKM;            // 2^{m+s}-1
static u128 betapow[128];      // beta^r mod 2^{m+s}
static u64 hval[128][128];    // hval[r][W] = window value for letter index r at prefix weight W
static u64 Ccnt[128][128];    // word counts per (W,r) for normalization check

static u128 powmod(u128 b,u128 e,u128 mask){u128 r=1;b&=mask;while(e){if(e&1)r=r*b&mask;b=b*b&mask;e>>=1;}return r;}

int main(int argc,char**argv){
    m=argc>1?atoi(argv[1]):20; s=argc>2?atoi(argv[2]):12; c=argc>3?atoi(argv[3]):5;
    theta=log2(3.0);
    int ms=m+s;
    if(ms>120){fprintf(stderr,"m+s>120\n");return 1;}
    MASKM=ms>=127?~(u128)0:((((u128)1)<<ms)-1);
    M2=s-c;
    // beta = 3^{-1} mod 2^{m+s}: for even ms, (2^{ms+1}+1)/3
    u128 beta;
    if(ms%2==0) beta=(((((u128)1)<<(ms+1)))+1)/3;
    else beta=powmod(3,(((u128)1)<<(ms-2))-1,MASKM);
    betapow[0]=1; for(int r=1;r<128;r++) betapow[r]=betapow[r-1]*beta&MASKM;
    // hval[r][W]: letter index r (1-based), prefix weight W -> window [t+c,t+s), t=m-W
    for(int r=1;r<128;r++)for(int W=0;W<128;W++){
        int t=m-W;
        if(t<0){hval[r][W]=0;continue;}
        int sh=t+c;
        u64 v = sh<ms ? (u64)(betapow[r]>>sh) : 0;
        hval[r][W]= v & ((1ULL<<M2)-1);
    }
    // DP counts first for N(m)
    memset(Ccnt,0,sizeof Ccnt);
    for(int r=0;r<=m;r++) Ccnt[m][r] = (r==0 || (double)m < (double)r*theta-1e-12)?1:0;
    for(int W=m-1;W>=0;W--)for(int r=0;r<=m;r++){
        if(r>0 && (double)W >= (double)r*theta-1e-12){Ccnt[W][r]=0;continue;}
        u64 tot=0;
        for(int a=1;a<=m-W;a++){int r2=r+1;u64 W2=W+a;
            if((double)W2 >= (double)r2*theta-1e-12)break; tot+=Ccnt[W2][r2];}
        Ccnt[W][r]=tot;
    }
    u64 N=Ccnt[0][0];
    fprintf(stderr,"m=%d s=%d c=%d M2=%d N=%llu beta=%llu\n",m,s,c,M2,N,beta);
    // Fourier: for each frequency u in 1..2^M2-1 compute T(u)=sum_paths prod exp(2pi i u h/M2)
    // DP[W][r] complex per u -- loop u outer for simplicity
    int nf=1<<M2;
    double *mag=malloc(nf*8);
    double complex *Tv=calloc(nf,sizeof(double complex));
    double maxv=0; int arg=0; double sumsq=0;
    for(int u=1;u<nf;u++){
        // dp[W][r]
        static double complex dp[128][128];
        memset(dp,0,sizeof dp);
        dp[0][0]=1.0;
        // process states in order of increasing W then r? transitions increase both -- need topo order
        // W increases and r increases each step -> iterate W 0..m, r 0..m
        for(int W=0;W<m;W++)for(int r=0;r<m;r++){
            if(dp[W][r]==0) continue;
            // validity of state (W,r): r==0 or W < r*theta
            if(r>0 && (double)W >= (double)r*theta-1e-12) continue;
            for(int a=1;a<=m-W;a++){
                int r2=r+1; u64 W2=W+a;
                if((double)W2 >= (double)r2*theta-1e-12) break;
                // contribution of letter r2 at prefix weight W: hval[r2][W]
                double complex phase = cexp(2.0*M_PI*I*u*(double)hval[r2][W]/(double)nf);
                dp[W2][r2] += dp[W][r]*phase;
            }
        }
        double complex T=0;
        for(int r=0;r<=m;r++) T+=dp[m][r];
        Tv[u]=T;
        double v=cabs(T); mag[u]=v; sumsq+=v*v;
        if(v>maxv){maxv=v;arg=u;}
    }
    double sq=sqrt((double)N);
    double expect=sqrt(2*log((double)nf))*sq;
    printf("G-FOURIER m=%d: max|T|=%.1f at u=%d  sqrtN=%.1f ratio=%.3f  E[max]~%.1f ratioE=%.3f  RMS=%.1f\n",
           m,maxv,arg,sq,maxv/sq,expect,maxv/expect,sqrt(sumsq/(nf-1)));
    // top 8 modes
    for(int i=0;i<8;i++){double mx=0;int am=-1;
        for(int u=1;u<nf;u++) if(mag[u]>mx){mx=mag[u];am=u;}
        if(am<0)break; printf("   #%d u=%d |T|=%.1f ratio=%.2f\n",i,am,mx,mx/sq); mag[am]=0;}
    // probe frequencies: |T(u)|/N decay vs m
    {int probes[]={1,3,7,15,31,63,95,127};
     for(int i=0;i<8;i++){int u=probes[i]%nf; if(u==0)continue;
        printf("   probe u=%d |T|/N=%.3e |T|/sqrtN=%.3f\n",u,mag[u]/(double)N,mag[u]/sq);}}
    // per-r decomposition at argmax u
    if(arg>0){
        int u=arg;
        static double complex dp[128][128];
        memset(dp,0,sizeof dp); dp[0][0]=1.0;
        for(int W=0;W<m;W++)for(int r=0;r<m;r++){
            if(dp[W][r]==0) continue;
            if(r>0 && (double)W >= (double)r*theta-1e-12) continue;
            for(int a=1;a<=m-W;a++){int r2=r+1; u64 W2=W+a;
                if((double)W2 >= (double)r2*theta-1e-12) break;
                double complex ph=cexp(2.0*M_PI*I*u*(double)hval[r2][W]/(double)nf);
                dp[W2][r2]+=dp[W][r]*ph;}
        }
        printf("   per-r |T_r(u=%d)|:\n",u);
        for(int r=0;r<=m;r++){double v=cabs(dp[m][r]);if(v>sq*0.03)printf("     r=%d |T_r|=%.1f (%.2f sqrtN)\n",r,v,v/sq);}
    }
    // inverse DFT -> occupancy c_g, max-multiplicity C, chi^2 vs uniform
    if(nf<=40000){
        double avg=(double)N/nf, maxc=0, chi2=0; int nempty=0;
        for(int g=0;g<nf;g++){
            double complex acc=(double)N; // T(0)
            for(int u=1;u<nf;u++) acc+=Tv[u]*cexp(-2.0*M_PI*I*u*(double)g/(double)nf);
            double cg=cabs(acc)/nf; // c_g = |sum|/nf is WRONG for real -- do real part
            // c_g must be real: Re(acc)/nf
            cg=creal(acc)/nf;
            if(cg>maxc)maxc=cg; if(cg<0.5)nempty++;
            double d=cg-avg; chi2+=d*d/avg;
        }
        printf("   OCCUPANCY: maxc=%.1f avg=%.2f C=%.3f chi2=%.1f(df=%d) empty=%d ParsevalB=%.4f\n",
               maxc,avg,maxc/avg,chi2,nf-1,nempty,sqrt((maxc/avg-1)/(double)nf));
    }
    return 0;
}
