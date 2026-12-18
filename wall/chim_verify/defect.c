// defect.c — for each "n E" record: bubble decomposition -> A,k,levels;
// exact Q(a) mod 3^A, c(a) = -Q*inv(2^{k+A}) mod 3^A, defect = log2(3^A/c)
// prints "E A k defect log2n"
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned __int128 u128;
typedef unsigned long long u64;

static u128 powmod(u128 b, u64 e, u128 m){ u128 r=1%m; b%=m; while(e){ if(e&1) r=(u128)((r*b)%m); b=(u128)((b*b)%m); e>>=1;} return r; }
static u128 invmod(u128 a, u128 m){ // a,m coprime; extended euclid on __int128 via int64 path not needed: use powmod(a, phi-1) too big; do egcd with __int128 signed
    __int128 t=0, nt=1, r=m, nr=a%m; u128 mm=m;
    while(nr){ __int128 q=r/nr; __int128 tmp;
        tmp=t-q*nt; t=nt; nt=tmp; tmp=r-q*nr; r=nr; nr=tmp; }
    if(t<0) t+=mm; return (u128)t;
}
static int pbit(u64 *v){int b=*v&1; *v = b? (u64)((3*(*v)+1)>>1) : (*v)>>1; return b;}

int main(int argc,char**argv){
    int ETH = argc>1? atoi(argv[1]) : 0;
    char line[256];
    while(fgets(line,sizeof line,stdin)){
        u64 n; int E;
        if(sscanf(line,"%llu %d",&n,&E)!=2) continue;
        if(E<ETH) continue;
        u64 cur=n; int rem=E, A=0,k=0;
        int lev[128];
        while(1){
            u64 vc=cur; int a=0;
            for(int i=0;i<rem;i++){ if(pbit(&vc)==1)a++; else break; }
            if(a<2 || a>=rem-2) break;
            u64 m=(cur+1)>>a;
            u128 p=1; for(int j=0;j<a;j++)p*=3;
            p=p*m;
            u128 vp=(p-1)/2;
            if(vp>~0ULL/4) break;
            cur=(u64)vp;
            rem-=a+1; A+=a; lev[k++]=a;
            if(k>120||rem<10) break;
        }
        if(k==0) continue;
        // modulus 3^A
        u128 mod=1; for(int j=0;j<A;j++) mod*=3;
        // Q = sum_j (2^{a_j}-3^{a_j}) * 2^{j+A_j} * 3^{A-A_{j+1}}  (mod 3^A)
        u128 Q=0; int Aj=0;
        for(int j=0;j<k;j++){
            int aj=lev[j];
            int A_next=Aj+aj;
            u128 t1 = powmod(2,aj,mod);           // 2^{a_j}
            u128 t2 = powmod(3,aj,mod);           // 3^{a_j}
            u128 num = (t1>=t2)? (t1-t2) : (mod + t1 - t2); // (2^aj - 3^aj) mod mod
            u128 f2 = powmod(2,(u64)(j+Aj),mod);  // 2^{j+A_j}
            u128 f3 = powmod(3,(u64)(A-A_next),mod); // 3^{A-A_{j+1}}
            Q = (Q + (u128)(((u128)num*f2)%mod*f3)%mod) % mod;
            Aj=A_next;
        }
        // c = -Q * inv(2^{k+A}) mod mod
        u128 inv2kA = invmod(powmod(2,(u64)(k+A),mod), mod);
        u128 c = (mod - (u128)((Q*inv2kA)%mod)) % mod;
        if(c==0) c=mod; // defect infinite guard
        double defect = A*log(3.0)/log(2.0) - log((double)(u64)(c> (u128)~0ULL? (u128)0:c))/log(2.0);
        // careful: c can exceed u64; compute log2(c) via long double on u128->long double
        long double lc = log2l((long double)c);
        defect = A*log2l(3.0L) - (double)lc;
        printf("%d %d %d %.4f %.4f\n",E,A,k,defect,log2((double)n));
    }
    return 0;
}
