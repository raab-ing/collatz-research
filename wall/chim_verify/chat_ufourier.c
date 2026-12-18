// chat_ufourier.c — Fourier spectrum of {U_comp mod 3^M} over all comps (parts>=2, sum<=A)
// U_{[x]+comp} = floor(U_comp/3^x) + 2^{-(m+2+x+S_comp)}   in Z_3   [verified 300/300]
// Unwind: suff_j = a[j..k-1]; U_{suff_j} = floor(U_{suff_{j+1}}/3^{a_j}) + 2^{-E_j}
//   E_j = k-j+1+S-prefix_j ; precision for U_{suff_j} is 3^{M+prefix_j}
// base U_{[a]} = spill + B ; spill=(Chat-c)/3^a ; Chat=(3^a-2^a)*2^{-(1+a)} ; B=-2^{-(a+2)}
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static int A,M;
static u64 MODP;          // 3^{M+A}
static u64 P3[64];        // 3^i exact (<3^40 fits u64)
static u64 INV2[700];     // 2^{-e} mod MODP
static double *Sr,*Si;    // Fourier sums size 3^M
static double *Wr,*Wi;    // roots of unity size 3^M
static long long cnt=0;
static int comp[64], curlen;
static u64 sb[64], sbd[64];
static int DO_FOURIER=1;

static u64 invmod(u64 a,u64 m){__int128 t=0,nt=1,r=m,nr=a%m;while(nr){__int128 q=r/nr,tmp;tmp=t-q*nt;t=nt;nt=tmp;tmp=r-q*nr;r=nr;nr=tmp;}if(t<0)t+=m;return(u64)t;}

// U of single part [a] mod 3^{M+S-a}
static u64 Ubase(int a, int S){
    int PS = M + S;               // Chat precision trits
    u64 modPS = P3[PS];
    u64 modP  = P3[PS - a];       // = 3^{M+S-a}
    u64 Pa    = P3[a];
    // p2s = 2^a mod 3^{M+S}
    u64 p2s=1; for(int i=0;i<a;i++) p2s=(u64)((u128)p2s*2%modPS);
    u64 p3s=P3[a]%modPS;
    u64 numv = (p3s>=p2s? p3s-p2s : modPS+p3s-p2s);   // 3^a-2^a mod 3^{M+S}
    u64 inv  = INV2[1+a]%modPS;                        // 2^{-(1+a)}
    u64 chat = (u64)((u128)numv*inv%modPS);            // Chat([a]) mod 3^{M+S}
    u64 cmod = chat % Pa;                              // canonical c mod 3^a
    u64 diff = (chat>=cmod? chat-cmod : modPS+chat-cmod); // ≡0 mod 3^a
    u64 spill = diff / Pa;                             // < 3^{M+S-a}
    u64 B = INV2[a+2]%modP; B = B? modP-B : 0;         // -2^{-(a+2)}
    return (spill + B)%modP;
}

static void emit(){
    int k=curlen, S=0;
    for(int i=0;i<k;i++)S+=comp[i];
    u64 U = Ubase(comp[k-1], S);          // mod 3^{M+S-a_{k-1}}
    int suffsum = comp[k-1];
    for(int j=k-2;j>=0;j--){
        int aj=comp[j];
        int Pnext = M + S - suffsum;      // trits of current U
        u64 v = U / P3[aj];               // floor(U/3^aj), < 3^{Pnext-aj}
        int Ej = k-j+1 + suffsum + aj;    // beta exponent
        int Pj  = Pnext - aj;
        u64 modJ = P3[Pj];
        u64 beta = INV2[Ej] % modJ;
        U = (v + beta)%modJ;
        suffsum += aj;
    }
    u64 u = U;                            // mod 3^M
    cnt++;
    // small-ball histogram: count u < 3^{M-s} for s=1..M-1, and u < 3^M/2^d
    u64 MM0=P3[M];
    for(int s=1;s<M;s++) if(u < P3[M-s]) sb[s]++;
    for(int d=1;d<=40;d++){ u64 thr=MM0/(1ULL<<d); if(thr && u<thr) sbd[d]++; }
    if(DO_FOURIER){
        u64 MM=P3[M];
        for(u64 t=0;t<MM;t++){
            u64 idx=(t*u)%MM;
            Sr[t]+=Wr[idx]; Si[t]+=Wi[idx];
        }
    }
}

static void rec(int rem){
    if(rem==0){emit();return;}
    for(int x=2;x<=rem;x++){comp[curlen++]=x;rec(rem-x);curlen--;}
}

int main(int argc,char**argv){
    A=atoi(argv[1]); M=atoi(argv[2]);
    if(argc>3) DO_FOURIER=atoi(argv[3]);
    if(M+A>40){fprintf(stderr,"M+A>40 overflow risk\n");return 1;}
    MODP=1;for(int i=0;i<M+A;i++)MODP*=3;
    P3[0]=1;for(int i=1;i<64;i++)P3[i]=P3[i-1]*3;
    u64 inv2 = invmod(2%MODP, MODP);
    INV2[0]=1%MODP; for(int i=1;i<700;i++) INV2[i]=(u64)((u128)INV2[i-1]*inv2%MODP);
    u64 MM=P3[M];
    if(DO_FOURIER){
        Sr=calloc(MM,sizeof(double)); Si=calloc(MM,sizeof(double));
        Wr=malloc(MM*sizeof(double)); Wi=malloc(MM*sizeof(double));
        for(u64 k=0;k<MM;k++){double ang=2*M_PI*(double)k/(double)MM; Wr[k]=cos(ang); Wi[k]=sin(ang);}
    }
    for(int s=2;s<=A;s++){curlen=0;rec(s);}
    if(DO_FOURIER){
        double maxr=0,rms=0; u64 argmax=0; long long zeros=0;
        double n2_0=Sr[0]*Sr[0]+Si[0]*Si[0];
        for(u64 t=1;t<MM;t++){
            double n2=Sr[t]*Sr[t]+Si[t]*Si[t];
            if(n2>maxr*maxr){maxr=sqrt(n2);argmax=t;}
            rms+=n2; if(n2<1e-9)zeros++;
        }
        rms=sqrt(rms/(MM-1));
        printf("A=%d M=%d comps=%lld MM=%llu max|S|(t>0)=%.1f t=%llu rms=%.1f sqrtN=%.1f max/sqrtN=%.3f zeros=%lld t0=%.1f\n",
            A,M,cnt,(unsigned long long)MM,maxr,(unsigned long long)argmax,rms,sqrt((double)cnt),maxr/sqrt((double)cnt),zeros,sqrt(n2_0));
        for(int r=0;r<8;r++){
            double best=0;u64 bt=0;
            for(u64 t=0;t<MM;t++){double n2=Sr[t]*Sr[t]+Si[t]*Si[t];if(n2>best){best=n2;bt=t;}}
            if(best<1e-9)break;
            printf("  #%d t=%llu |S|=%.1f\n",r+1,(unsigned long long)bt,sqrt(best));
            Sr[bt]=Si[bt]=0;
        }
    } else {
        printf("A=%d M=%d comps=%lld (hist only)\n",A,M,cnt);
    }
    // small-ball: P(u < 3^{M-s}) vs 3^{-s}
    printf("  P(u<3^{M-s})/3^{-s}:");
    for(int s=1;s<M;s++){
        double p=(double)sb[s]/(double)cnt, v=pow(3.0,-s);
        printf(" s%d:%.3f",s,p/v);
    }
    printf("\n  P(u<3^M/2^d)/2^{-d}:");
    for(int d=1;d<=40;d++){
        u64 thr=P3[M]/(1ULL<<d); if(!thr) break;
        double p=(double)sbd[d]/(double)cnt, v=ldexp(1.0,-d);
        printf(" d%d:%.3f",d,p/v);
    }
    printf("\n");
    return 0;
}
