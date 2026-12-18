// Fourier transform of the realizer residue r_w mod 2^m over PSC words.
// r_w = -sum_r 2^{W_{r-1}} * 3^{-r}  (mod 2^m)
// T(u) = sum_w exp(2 pi i u r_w / 2^m) = sum_paths prod_r exp(2 pi i u * resval[r][W] / 2^{m-W})
// where resval[r][W] = 3^{-r} mod 2^{m-W}  -- local in (W,r): DP-able, no enumeration.
// Frequencies u are SAMPLED (2^m too many to enumerate); reports |T|/sqrtN, |T|/N.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <complex.h>
#include <time.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static int m;
static double theta;
static u64 resval[80][80];   // resval[r][W] = 3^{-r} mod 2^{m-W}, r=1..m, W=0..m-1
static u64 Ccnt[80][80];

static u128 powmod(u128 b,u128 e,u128 mask){u128 r=1;b&=mask;while(e){if(e&1)r=r*b&mask;b=b*b&mask;e>>=1;}return r;}

// DP for one frequency u (u128 to allow m up to ~120). Returns T(u).
static double complex T_of_u(u128 u){
    static double complex dp[80][80];
    memset(dp,0,sizeof dp);
    dp[0][0]=1.0;
    for(int W=0;W<m;W++)for(int r=0;r<m;r++){
        if(dp[W][r]==0) continue;
        if(r>0 && (double)W >= (double)r*theta-1e-12) continue;
        int md = m - W;              // modulus bits for this letter's phase: 2^{m-W}
        u128 mask = md>=127 ? ~(u128)0 : ((((u128)1)<<md)-1);
        u128 um = u & mask;          // u mod 2^{m-W}
        for(int a=1;a<=m-W;a++){
            int r2=r+1; u64 W2=W+a;
            if((double)W2 >= (double)r2*theta-1e-12) break;
            // phase = exp(2pi i * u * resval[r2][W] / 2^{m-W}) mod 1
            // frac = (um * resval) mod 2^{m-W} / 2^{m-W}
            u128 t = (um * (u128)resval[r2][W]) & mask;
            double frac = (double)t / ldexp(1.0, md);
            double complex ph = cexp(2.0*M_PI*I*frac);
            dp[W2][r2] += dp[W][r]*ph;
        }
    }
    double complex T=0;
    for(int r=0;r<=m;r++) T+=dp[m][r];
    return T;
}

int main(int argc,char**argv){
    m=argc>1?atoi(argv[1]):20;
    int nsamp=argc>2?atoi(argv[2]):2000;
    int mode=argc>3?atoi(argv[3]):0;   // 0=odd u, 1=random u, 2=structured u=k*odd
    theta=log2(3.0);
    if(m>60){fprintf(stderr,"m>60 too big for u64 resval\n");return 1;}
    // resval[r][W] = 3^{-r} mod 2^{m-W}: compute beta_W = 3^{-1} mod 2^{m-W} then power
    for(int W=0;W<m;W++){
        int md=m-W;
        u128 mask = md>=127 ? ~(u128)0 : ((((u128)1)<<md)-1);
        u128 beta;
        if(md==1) beta=1;                                     // 3^{-1} = 1 mod 2
        else if(md%2==0) beta=(((((u128)1)<<(md+1)))+1)/3;   // (2^{md+1}+1)/3 = 3^{-1} mod 2^{md}
        else beta=powmod(3,(((u128)1)<<(md-2))-1,mask); // 3^{2^{md-2}-1} = 3^{-1} mod 2^{md}
        u128 p=1;
        for(int r=1;r<=m;r++){ p=p*beta&mask; resval[r][W]=(u64)p; }
    }
    // sanity: 3 * resval[1][W] == 1 mod 2^{m-W}
    for(int W=0;W<m;W+=7){
        int md=m-W; u128 mask=((((u128)1)<<md)-1);
        if((((u128)3*resval[1][W])&mask) != 1){fprintf(stderr,"resval check fail W=%d\n",W);return 1;}
    }
    // counts N(m)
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
    double sq=sqrt((double)N);
    fprintf(stderr,"m=%d N=%llu sqrtN=%.1f\n",m,N,sq);
    // T(0) check = N
    { double complex T0=T_of_u(0); fprintf(stderr,"T(0)=%.1f (should be N=%llu)\n",creal(T0),N); }
    // sample frequencies
    srand(12345+m*7919);
    double maxr=0; u128 argu=0; double sumln=0; int cnt=0;
    double maxrN=0;
    for(int i=0;i<nsamp;i++){
        u128 u;
        if(mode==0){ // odd u in [1,2^m)
            u = ((u128)rand()<<32 | rand()) & ((((u128)1)<<m)-1);
            u |= 1;
        } else if(mode==1){ // uniform random
            u = ((u128)rand()<<96 | (u128)rand()<<64 | (u128)rand()<<32 | rand()) & ((((u128)1)<<m)-1);
            if(u==0) u=1;
        } else if(mode==2){ // u = k * 2^{m-j} with small odd k -- low-valuation modes
            int j = 1 + rand()%(m/2);
            u128 base = ((u128)1)<<(m-j);
            u = base * (1 + 2*(rand()%(1<<(j<20?j:20))));
            u &= ((((u128)1)<<m)-1); if(u==0)u=1;
        } else if(mode==3){ // SMALL u in [1, 2^{m/2}] -- the dangerous low-frequency modes
            int hb = m/2;
            u = ((u128)rand()<<32 | rand()) & ((((u128)1)<<hb)-1);
            u |= 1; if(u==0)u=1;
        } else { // mode 5: u = 2^j * odd for fixed j (arg j via env JJ) -- probes +2^{m-1-j} symmetry
            int j = getenv("JJ")?atoi(getenv("JJ")):0;
            u128 odd = ((u128)rand()<<32 | rand()) & ((((u128)1)<<(m-j>2?m-j:2))-1);
            odd |= 1;
            u = (odd << j) & ((((u128)1)<<m)-1); if(u==0)u=1;
        }
        double complex T=T_of_u(u);
        double v=cabs(T);
        double r=v/sq, rN=v/(double)N;
        if(r>maxr){maxr=r;argu=u;}
        if(rN>maxrN)maxrN=rN;
        sumln+=log(v+1e-9); cnt++;
    }
    printf("RES-FOURIER m=%d mode=%d n=%d: max|T|/sqrtN=%.3f (u=%llu)  max|T|/N=%.3e  geomean|T|=%.3e\n",
           m,mode,nsamp,maxr,(u64)argu,maxrN,exp(sumln/cnt));
    return 0;
}
