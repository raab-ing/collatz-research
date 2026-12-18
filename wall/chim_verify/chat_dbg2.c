#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 u128;
typedef unsigned long long u64;
static void p128(u128 x){ char b[64]; int i=63; b[i]=0; if(!x){printf("0");return;} while(x){b[--i]='0'+x%10;x/=10;} printf("%s",b+i); }
static u128 powmod(u128 b,u64 e,u128 m){u128 r=1%m;b%=m;while(e){if(e&1)r=(u128)((r*b)%m);b=(u128)((b*b)%m);e>>=1;}return r;}
static u128 invmod(u128 a,u128 m){__int128 t=0,nt=1,r=m,nr=a%m;while(nr){__int128 q=r/nr,tmp;tmp=t-q*nt;t=nt;nt=tmp;tmp=r-q*nr;r=nr;nr=tmp;}if(t<0)t+=m;return(u128)t;}
int main(){
    u128 mod=1; for(int i=0;i<24;i++)mod*=3;
    printf("mod=");p128(mod);printf("\n");
    // test invmod: inv(2^8) * 2^8 == 1 ?
    u128 i8=invmod(powmod(2,8,mod),mod);
    printf("inv check: "); p128((i8*powmod(2,8,mod))%mod); printf(" (want 1)\n");
    // base h for aL=7
    u128 h=((powmod(3,7,mod)-powmod(2,7,mod)+mod)%mod)*invmod(powmod(2,8,mod),mod)%mod;
    printf("base h=");p128(h);printf("\n");
    // python: Chat([7]) mod 3^24 = (3^7-2^7)*inv(2^8) mod 3^24
    return 0;
}
