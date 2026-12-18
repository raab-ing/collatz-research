// For each (n,E) record with E>=ETH: full bubble decomposition -> A,k,skellen,skeln
// prints "E A k skellen log2skeln log2n"
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define ETH 400
// parity bit at position i of orbit of v (v fits u64 during meander for n<=1e12? values ~2n ok)
// we need first 'len' parity bits of v's orbit; v may grow ~e^{0.0013L}*v ~ 2v fine for u64 if v<4e18
static int pbit(unsigned long long *v){int b=*v&1; *v = b? (3*(*v)+1)>>1 : (*v)>>1; return b;}
int leadrun(unsigned long long v,int len){ // parity word of v, first len bits, count leading 1s
    int a=0;
    for(int i=0;i<len;i++){ if(pbit(&v)==1) a++; else break; }
    return a;
}
int main(int argc,char**argv){
    const char* pat = argc>1? argv[1] : "big_records_";
    // read all big_records_*.txt via shell glob is easier in bash; here read stdin lines "n E"
    char line[256];
    while(fgets(line,sizeof line,stdin)){
        unsigned long long n; int E;
        if(sscanf(line,"%llu %d",&n,&E)!=2) continue;
        if(E<ETH) continue;
        // decompose: cur=n, rem=E
        unsigned long long cur=n; int rem=E, A=0,k=0;
        while(1){
            // parity word of cur for rem bits -> need leadrun only but must consume bits
            // leadrun consumes bits of a COPY
            unsigned long long vc=cur; int a=0;
            for(int i=0;i<rem;i++){ if(pbit(&vc)==1)a++; else break; }
            if(a<2 || a>=rem-2) break;
            // n_level = 2^a m -1 = cur  => m=(cur+1)/2^a ; vp=(3^a m -1)/2
            unsigned long long m=(cur+1)>>a;
            // 3^a * m in u128
            unsigned __int128 p=1; for(int j=0;j<a;j++)p*=3;
            p=p*m; // 3^a m
            unsigned __int128 vp=(p-1)/2;
            if(vp>~0ULL/4) break; // safety
            cur=(unsigned long long)vp;
            rem-=a+1; A+=a; k++;
            if(k>60||rem<10) break;
        }
        // skellen=rem, skeln=cur
        printf("%d %d %d %d %.4f %.4f\n",E,A,k,rem,log2((double)cur),log2((double)n));
    }
    return 0;
}
