// chat_ufourier128.c — u128 version: M+A <= 78. Histogram + optional Fourier (M<=12 sane).
// Same math as chat_ufourier.c. mulmod via double-and-add (u128 product overflows).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned __int128 u128;
typedef unsigned long long u64;
static int A,M,DO_FOURIER=1;
static u128 MODP, P3[80], INV2[800];
static double *Sr,*Si,*Wr,*Wi;
static long long cnt=0;
static int comp[80], curlen;
static u64 sb[80], sbd[80];

static u128 mulmod(u128 a,u128 b,u128 m){
    u128 r=0; a%=m;
    while(b){ if(b&1){ r+=a; if(r>=m)r-=m; } a+=a; if(a>=m)a-=m; b>>=1; }
    return r;
}
// U of single part [a] mod 3^{M+S-a}
static u128 Ubase(int a,int S){
    int PS=M+S;
    u128 modPS=P3[PS], modP=P3[PS-a], Pa=P3[a];
    u128 p2s=1; for(int i=0;i<a;i++){p2s+=p2s; if(p2s>=modPS)p2s-=modPS;}
    u128 p3s=P3[a]%modPS;
    u128 numv=(p3s>=p2s?p3s-p2s:modPS+p3s-p2s);
    u128 inv=INV2[1+a]%modPS;
    u128 chat=mulmod(numv,inv,modPS);
    u128 cmod=chat%Pa;
    u128 diff=(chat>=cmod?chat-cmod:modPS+chat-cmod);
    u128 spill=diff/Pa;
    u128 B=INV2[a+2]%modP; B=B?modP-B:0;
    u128 U=(spill+B)%modP;
    return U;
}
static void emit(){
    int k=curlen,S=0;
    for(int i=0;i<k;i++)S+=comp[i];
    u128 U=Ubase(comp[k-1],S);
    int suffsum=comp[k-1];
    for(int j=k-2;j>=0;j--){
        int aj=comp[j];
        int Pnext=M+S-suffsum;
        u128 v=U/P3[aj];
        int Ej=k-j+1+suffsum+aj;
        int Pj=Pnext-aj;
        u128 modJ=P3[Pj];
        u128 beta=INV2[Ej]%modJ;
        U=(v+beta)%modJ;
        suffsum+=aj;
    }
    // U mod 3^M ; convert to u64 (M<=24 -> 3^24~2.8e11 fits)
    u64 MM=(u64)P3[M];
    u64 u=(u64)(U%P3[M]);
    cnt++;
    for(int s=1;s<M;s++) if(u < (u64)P3[M-s]) sb[s]++;
    u128 MMp=P3[M];
    for(int d=1;d<=60;d++){ u128 thr=MMp/((u128)1<<d); if(!thr)break; if((u128)u<thr) sbd[d]++; }
    if(DO_FOURIER){
        for(u64 t=0;t<MM;t++){
            u64 idx=(u64)(((u128)t*u)%(u128)MM);
            Sr[t]+=Wr[idx]; Si[t]+=Wi[idx];
        }
    }
}
static void rec(int rem){
    if(rem==0){emit();return;}
    for(int x=2;x<=rem;x++){comp[curlen++]=x;rec(rem-x);curlen--;}
}
static void pu128(u128 x){ if(x>=10)pu128(x/10); putchar('0'+(int)(x%10)); }
int main(int argc,char**argv){
    A=atoi(argv[1]); M=atoi(argv[2]);
    if(argc>3) DO_FOURIER=atoi(argv[3]);
    if(M+A>78){fprintf(stderr,"M+A>78\n");return 1;}
    MODP=1; for(int i=0;i<M+A;i++)MODP*=3;
    P3[0]=1; for(int i=1;i<80;i++)P3[i]=P3[i-1]*3;
    u128 inv2=(MODP+1)/2;   // 2^{-1} mod 3^{M+A}
    INV2[0]=1; for(int i=1;i<800;i++) INV2[i]=mulmod(INV2[i-1],inv2,MODP);
    u64 MM=(u64)P3[M];
    if(DO_FOURIER){
        Sr=calloc(MM,sizeof(double)); Si=calloc(MM,sizeof(double));
        Wr=malloc(MM*sizeof(double)); Wi=malloc(MM*sizeof(double));
        for(u64 k=0;k<MM;k++){double ang=2*M_PI*(double)k/(double)MM; Wr[k]=cos(ang); Wi[k]=sin(ang);}
    }
    for(int s=2;s<=A;s++){curlen=0;rec(s);}
    printf("A=%d M=%d comps=%lld classes=",A,M,cnt); pu128(P3[M]); printf("\n");
    printf("  P(u<3^{M-s})/3^{-s}:");
    for(int s=1;s<M;s++){
        if(sb[s]==0 && s>4) break;
        double p=(double)sb[s]/(double)cnt, v=pow(3.0,-s);
        printf(" s%d:%.3f",s,p/v);
    }
    printf("\n  P(u<3^M/2^d)/2^{-d}:");
    for(int d=1;d<=60;d++){
        u128 thr=P3[M]/((u128)1<<d); if(!thr)break;
        double p=(double)sbd[d]/(double)cnt, v=ldexp(1.0,-d);
        printf(" d%d:%.3f",d,p/v);
    }
    printf("\n");
    if(DO_FOURIER){
        double maxr=0; u64 argmax=0;
        for(u64 t=1;t<MM;t++){double n2=Sr[t]*Sr[t]+Si[t]*Si[t];if(n2>maxr*maxr){maxr=sqrt(n2);argmax=t;}}
        printf("  max|S|(t>0)=%.1f t=%llu sqrtN=%.1f ratio=%.3f\n",maxr,(unsigned long long)argmax,sqrt((double)cnt),maxr/sqrt((double)cnt));
    }
    return 0;
}
