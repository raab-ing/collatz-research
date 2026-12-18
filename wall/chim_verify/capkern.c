// THE CAPTURE KERNEL: for odd values in each magnitude bin [2^b,2^b+1),
// fraction dying within K steps (K=15,30) — the local capture density.
// exact enumeration up to 2^24. the kernel shape discriminates zone models.
#include <stdio.h>
#include <math.h>
int main(){
    static double dead15[30],dead30[30],tot[30],dead5gate[30];
    // enumerate odd v in [3, 2^24)
    for(long long v=3;v<(1LL<<24);v+=2){
        int b=63-__builtin_clzll((unsigned long long)v);
        unsigned long long x=v;
        int steps=0,d15=0,d30=0,g5=0;
        unsigned long long lastodd=0;
        while(x!=1 && steps<30){
            if(x&1)lastodd=x;
            x=(x&1)?(3*x+1)/2:x/2;
            steps++;
            if(x==1){
                if(steps<=15)d15=1;
                d30=1;
                if(lastodd==5)g5=1;
                break;
            }
        }
        if(b<30){
            tot[b]+=1;
            if(d15)dead15[b]+=1;
            if(d30)dead30[b]+=1;
            if(g5)dead5gate[b]+=1;
        }
    }
    printf("bin   odd-count      P(die<=15)  P(die<=30)  P(die30 via gate5)\n");
    for(int b=2;b<24;b++){
        if(tot[b]>0)
            printf(" %2d   %.2e     %.6f    %.6f     %.6f\n",
                b,tot[b],dead15[b]/tot[b],dead30[b]/tot[b],dead5gate[b]/tot[b]);
    }
    return 0;
}
