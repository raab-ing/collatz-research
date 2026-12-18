#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned __int128 u128;
typedef unsigned long long u64;
static u128 powmod(u128 b,u64 e,u128 m){u128 r=1%m;b%=m;while(e){if(e&1)r=(u128)((r*b)%m);b=(u128)((b*b)%m);e>>=1;}return r;}
static u128 invmod(u128 a,u128 m){__int128 t=0,nt=1,r=m,nr=a%m;while(nr){__int128 q=r/nr,tmp;tmp=t-q*nt;t=nt;nt=tmp;tmp=r-q*nr;r=nr;nr=tmp;}if(t<0)t+=m;return(u128)t;}
int main(){
    int comp[4]={5,10,2,7}; int k=4,A=24;
    u128 mod=1; for(int i=0;i<A;i++)mod*=3;
    int Suf[8]={0}; for(int j=k-1;j>=0;j--)Suf[j]=Suf[j+1]+comp[j];
    int aL=comp[k-1];
    u128 h=((powmod(3,aL,mod)-powmod(2,aL,mod)+mod)%mod)*invmod(powmod(2,1+aL,mod),mod)%mod;
    u128 val=h;
    printf("base h done\n");
    for(int j=k-2;j>=0;j--){
        int aj=comp[j]; int rj=k-1-j; int Sj=Suf[j+1];
        u128 hh=((powmod(3,aj,mod)-powmod(2,aj,mod)+mod)%mod)*invmod(powmod(2,rj+1+aj+Sj,mod),mod)%mod;
        u128 p3=1; for(int x=0;x<Sj;x++)p3=(p3*3)%mod;
        printf("j=%d aj=%d rj=%d Sj=%d hh_bits=%d\n",j,aj,rj,Sj,(int)(hh?64-__builtin_clzll((unsigned long long)(hh>>64?hh>>64:hh)):0));
        val=(val+p3*hh)%mod;
    }
    // print val top bits
    int bl=0; u128 t=val; while(t){bl++;t>>=1;}
    printf("val bits=%d (expect ~28 for defect 11)\n",bl);
    return 0;
}
