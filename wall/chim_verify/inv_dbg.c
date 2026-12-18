#include <stdio.h>
typedef unsigned __int128 u128;
typedef long long i64;
static void p128(u128 x){ char b[64]; int i=63; b[i]=0; if(!x){printf("0");return;} while(x){b[--i]='0'+x%10;x/=10;} printf("%s",b+i); }
static void pi128(__int128 x){ if(x<0){printf("-");x=-x;} p128((u128)x); }
int main(){
    u128 m=1; for(int i=0;i<24;i++)m*=3;
    u128 a=256;
    // manual euclid with prints
    __int128 t=0,nt=1,r=m,nr=a%m;
    int it=0;
    while(nr && it<50){
        __int128 q=r/nr,tmp;
        tmp=t-q*nt; t=nt; nt=tmp;
        tmp=r-q*nr; r=nr; nr=tmp;
        it++;
    }
    printf("iters=%d r=",it); pi128(r); printf(" t="); pi128(t); printf("\n");
    if(t<0)t+=m;
    printf("t+m="); pi128(t); printf("\n");
    // verify t*a mod m
    u128 tt=(u128)t;
    printf("check t*a mod m = "); p128((tt*a)%m); printf("\n");
    return 0;
}
