// chat_enum.c — enumerate all compositions (a_1..a_k), a_i>=2, sum=A, k levels
// compute Chat(a) mod 3^A via prepend recursion, track min residue & defect stats
// usage: ./chat_enum A kmax  -> for each k=1..kmax with sum=A? or fixed A,k?
// We enumerate by (A,k): all compositions of A into k parts each >=2.
// Recursion builds suffix->prefix; at each prepend update Chat mod 3^A.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static u128 powmod(u128 b,u64 e,u128 m){u128 r=1%m;b%=m;while(e){if(e&1)r=(u128)((r*b)%m);b=(u128)((b*b)%m);e>>=1;}return r;}
static u128 invmod(u128 a,u128 m){__int128 t=0,nt=1,r=m,nr=a%m;while(nr){__int128 q=r/nr,tmp;tmp=t-q*nt;t=nt;nt=tmp;tmp=r-q*nr;r=nr;nr=tmp;}if(t<0)t+=m;return(u128)t;}

static int A,K;
static u128 MOD;         // 3^A
static u128 P3[64];      // powers of 3 mod MOD
static int a[64];        // composition being built (a[0]=first ... a[K-1]=last)
// We build from the tail: pos j means we've fixed a[j..K-1]; Chat of suffix known mod 3^{S_j}
// suffix sum S = sum a[j..K-1], levels r = K-j
// Chat_full mod 3^A accumulates: when we prepend a[j-1] we add 3^{S}*Hhat
// Simpler: at leaf compute Chat via series directly O(K).

static u128 Chat_series(int *comp,int k,u128 mod){
    // mod = 3^A ; compute -Q*inv(2^{k+A}) mod 3^A using series form
    // Chat = Chat([a_{k-1}]) + sum_{j=0}^{k-2} 3^{S_j} Hhat(a_j; k-1-j, S_j)
    // all mod 3^A ; Hhat = (3^a - 2^a)*inv(2^{r+1+a+S}) mod 3^A  -- but need mod 3^{A-S_j} really;
    // using mod 3^A is fine since extra high digits get scaled out? No: 3^{S_j}*h mod 3^A needs h mod 3^{A-S_j}
    // h mod 3^A has more digits than needed -> digits >= A-S_j scale to >=3^A -> vanish mod 3^A. SAFE.
    int Suf[70]; Suf[k]=0;
    for(int j=k-1;j>=0;j--) Suf[j]=Suf[j+1]+comp[j];
    u128 val=0;
    // base: single [a_{k-1}]
    {
        int aL=comp[k-1];
        u128 h=((powmod(3,aL,mod)-powmod(2,aL,mod)+mod)%mod)*invmod(powmod(2,1+aL,mod),mod)%mod;
        val=h; // Chat([aL]) = (3^a-2^a)*2^{-(1+a)}  -- sign? Chat=-Q*inv, Q=2^a-3^a -> Chat=-(2^a-3^a)*inv=(3^a-2^a)*inv YES
    }
    for(int j=k-2;j>=0;j--){
        int aj=comp[j]; int rj=k-1-j; int Sj=Suf[j+1];
        u128 h=((powmod(3,aj,mod)-powmod(2,aj,mod)+mod)%mod)*invmod(powmod(2,rj+1+aj+Sj,mod),mod)%mod;
        val=(val + P3[Sj]*h)%mod;   // P3[Sj]=3^{Sj} mod MOD -- but Sj can exceed A? no Sj<A
    }
    return val;
}

static u128 best; static long long cnt,z; static int Kglob;
static void dfs(int pos,int rem){ // fill a[pos], remaining sum rem, levels left
    if(pos==Kglob-1){ a[pos]=rem; // last gets all remaining (must be >=2)
        if(rem<2) return;
        cnt++;
        u128 c=Chat_series(a,Kglob,MOD); if(c==0)z++;
        if(c>0 && c<best) best=c;
        return;
    }
    // a[pos] in [2, rem-2*(Kglob-1-pos)]
    int hi=rem-2*(Kglob-1-pos);
    for(int v=2;v<=hi;v++){ a[pos]=v; dfs(pos+1,rem-v); }
}

int main(int argc,char**argv){
    A=atoi(argv[1]); Kglob=atoi(argv[2]);
    MOD=1; for(int i=0;i<A;i++) MOD*=3;
    for(int i=0;i<64;i++){ u128 p=1; for(int j=0;j<i;j++) p=(p*3)%MOD; P3[i]=p; }
    best=MOD; cnt=0; z=0;
    dfs(0,A);
    // defect = log2(MOD/best) approx via bit length
    // print best residue and defect
    // defect = log2(3^A / c) = A*log2(3) - log2(c)
    // compute log2(c) via top bits
    u128 c=best;
    int bl=0; u128 t=c; while(t){bl++;t>>=1;}
    // log2(c): take top 60 bits
    int sh = bl>60 ? bl-60 : 0;
    long double top = (long double)(unsigned long long)(c>>sh);
    long double lc = sh + log2l(top);
    long double defect = A*1.584962500721156L - lc;
    printf("A=%d K=%d comps=%lld minChat_bits=%d defect~%.2f log2#comp~%.1f\n",
        A,Kglob,cnt,bl,(double)defect, log2((double)cnt));
    return 0;
}
