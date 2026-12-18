#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static int m,L,s,B; static double theta; static u128 MASKL; static u128 inv3pow[128];
static u64 curW; static int curr; static u128 curS; static int nfreq;
static double *re,*im; static u64 ncnt,thr;
static u128 powmod(u128 b,u64 e){u128 r=1;b&=MASKL;while(e){if(e&1)r=(u128)((u128)r*b&MASKL);b=(u128)((u128)b*b&MASKL);e>>=1;}return r;}
static void dfs(){
    if(curW==m){u128 R=(MASKL+1-(curS&MASKL))&MASKL;u64 rv=(u64)(R&((((u128)1)<<m)-1));
        if(rv<thr){u64 sp=(u64)((R>>m)&((((u128)1)<<s)-1));ncnt++;
            for(int t=1;t<nfreq;t++){double a=2.0*M_PI*t*sp/(double)(1<<s);re[t]+=cos(a);im[t]+=sin(a);}}
        return;}
    for(int a=1;a<=(int)(m-curW);a++){u64 W2=curW+a;int r2=curr+1;
        if((double)W2>=(double)r2*theta-1e-12)break;
        u128 term=(u128)((((u128)1)<<curW)*inv3pow[r2]&MASKL);
        curS=(curS+term)&MASKL;curW=W2;curr=r2;dfs();curW-=a;curr--;curS=(curS+MASKL+1-term)&MASKL;}
}
int main(int argc,char**argv){
    m=atoi(argv[1]);L=atoi(argv[2]);s=atoi(argv[3]);B=atoi(argv[4]);
    theta=log2(3.0);MASKL=(((u128)1)<<L)-1;
    u128 inv3; if(L%2==0)inv3=((((u128)1)<<(L+1))+1)/3; else {u64 e=1ULL<<(L-2);inv3=powmod(3,e-1);}
    inv3pow[0]=1;for(int r=1;r<128;r++)inv3pow[r]=(u128)((u128)inv3pow[r-1]*inv3&MASKL);
    nfreq=1<<s;re=calloc(nfreq,8);im=calloc(nfreq,8);
    thr=(B<=0)?~0ULL:(1ULL<<B);curS=0;curW=0;curr=0;dfs();
    // top 15 modes
    for(int i=0;i<15;i++){double mx=0;int am=-1;
        for(int t=1;t<nfreq;t++){double v=hypot(re[t],im[t]);if(v>mx){mx=v;am=t;}}
        if(am<0)break; printf("  #%d t=%d |S|=%.1f ratio=%.2f\n",i,am,mx,mx/sqrt((double)ncnt));
        re[am]=im[am]=0;}
    return 0;
}
