#include <stdio.h>
#include <stdint.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static u64 pow3[64];
static inline u64 lift_realizer(u64 w, int j) {
    u64 n = 0, B = 0; int s = 0;
    u64 jmask = (1ULL << j) - 1;
    for (int i = 0; i < j; i++) {
        int wi = (w >> i) & 1;
        u64 p3 = pow3[s];
        u64 mod = (1ULL << (i + 1)) - 1;
        if (i + 1 >= 64) mod = ~0ULL; else p3 &= mod;
        u64 base = (p3 * n + B) & mod;
        if (((base >> i) & 1) != (u64)wi) n += (1ULL << i);
        if (wi) { B = 3 * B + (1ULL << i); s++; }
        B &= jmask;
    }
    return n & jmask;
}
int main(){
    pow3[0]=1; for(int i=1;i<64;i++) pow3[i]=pow3[i-1]*3ULL;
    u64 w=0x2555ff73fULL; int j=33;
    u64 r=lift_realizer(w,j);
    printf("r_w=%llu (expect 6271768895)\n",(unsigned long long)r);
    // simulate first 20 steps print
    u128 x=r;
    for(int i=1;i<=20;i++){
        if((x&1)==0) x>>=1; else x=(3*x+1)>>1;
        printf("step %d: x=%llu%s\n",i,(unsigned long long)x, x<(u128)r?"  <-- DESCENT":"");
    }
    // full descent
    x=r; long long fd=-1;
    for(long long i=1;i<=5000000;i++){
        if((x&1)==0) x>>=1; else x=(3*x+1)>>1;
        if(x<(u128)r){fd=i;break;}
    }
    printf("first_descent=%lld\n",fd);
    return 0;
}
