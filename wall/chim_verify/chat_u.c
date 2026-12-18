// chat_u.c — histogram U_comp mod 3^M over all compositions (parts>=2, sum<=A)
// U recursion (tail->head): U_{[x]+comp} = floor(U_comp/3^x) + 2^{-(m+2+x+S)}
// state carried mod 3^{M+XMAX}; final answer U mod 3^M.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static int A,M,XMAX; static u64 MODP, MODM;
static u64 P3[64], T2i[600], INV2[600];
static u64 invmod(u64 a,u64 m){__int128 t=0,nt=1,r=m,nr=a%m;while(nr){__int128 q=r/nr,tmp;tmp=t-q*nt;t=nt;nt=tmp;tmp=r-q*nr;r=nr;nr=tmp;}if(t<0)t+=m;return(u64)t;}
// U of single-element [a]: compute directly via Chat formula mod 3^{M+XMAX}
// Chat([a]) = (3^a-2^a)*2^{-(1+a)} ; c = Chat mod 3^a = -2^{-1} mod 3^a
// spill = (Chat - c)/3^a ; U = spill + B, B=-2^{-(a+2)}
// Chat([a]) mod 3^{M+XMAX}: num=(3^a-2^a) mod P, den=2^{1+a}
static u64 Ubase(int a){
    u64 P=MODP;
    u64 num = (P3[a]>=T2i[a]? P3[a]-T2i[a] : P+P3[a]-T2i[a]); // 3^a-2^a mod P (P=3^{M+XMAX}, a<=XMAX so 3^a<P ok if a<M+XMAX)
    u64 chat = num*INV2[1+a]%P;
    // c = chat mod 3^a = -2^{-1} mod 3^a ; lift: cmod = (-inv2[1]) mod 3^a -- compute -2^{-1} mod 3^a as residue then it's <3^a
    // spill = (chat - c_lift)/3^a where c_lift = canonical rep of chat mod 3^a in [0,3^a)
    u64 Pa=1; for(int i=0;i<a;i++)Pa*=3;
    u64 cmod = chat%Pa;
    // spill = (chat - cmod)/3^a  -- but chat here is mod 3^{M+XMAX}; the true Chat([a]) is a fixed
    // 3-adic integer; its mod 3^{M+XMAX} rep IS chat. c(comp) canonical = chat mod 3^a = cmod.
    // spill = (chat - cmod)/3^a -- needs chat >= cmod; chat mod 3^{M+XMAX} may be < cmod? no: cmod<3^a<=chat? not nec.
    // Use: spill*3^a = chat - cmod  in Z_3 mod 3^{M+XMAX-a}: compute (chat - cmod) mod P then /3^a exact
    u64 diff = (chat>=cmod? chat-cmod : P+chat-cmod);
    // diff divisible by 3^a? chat ≡ cmod mod 3^a yes
    u64 spill = diff/Pa; // integer div ok since diff< P and divisible? diff = k*3^a mod P -- hmm diff mod P = chat-cmod mod P, and chat-cmod ≡0 mod3^a as integers? chat,cmod< P, chat mod 3^a = cmod so chat-cmod = q*3^a exactly (no wrap since chat>=cmod? if chat<cmod added P -- P=3^{M+XMAX} divisible by 3^a so still ≡0 mod3^a)
    // B = -2^{-(a+2)} mod P
    u64 B = INV2[a+2]; B = B? P-B : 0; // -inv
    u64 U = (spill + B)%P;
    return U%MODM;
}
static u64 *hist;
static long long cnt=0;
static int comp[64];
static void emit(){
    // comp[0..k-1] head..tail ; build U tail->head
    int k=0; while(comp[k]>=0)k++;
    // find k: comp terminated by -1? we store length separately -- use global curlen
}
static int curlen;
static u64 Uwork;
static void rec(int rem){
    if(rem==0){
        // process composition comp[0..curlen-1]
        // U of last element then prepend backwards
        int a_last=comp[curlen-1];
        u64 U=Ubase(a_last); // mod 3^M only -- need higher precision for shifts!
        // PROBLEM: Ubase returns mod 3^M but shifts need mod 3^{M+x}; store full
        cnt++;
        return;
    }
    for(int x=2;x<=rem;x++){comp[curlen++]=x;rec(rem-x);curlen--;}
}
int main(int argc,char**argv){
    A=atoi(argv[1]); M=atoi(argv[2]); XMAX=A;
    MODP=1;for(int i=0;i<M+XMAX;i++)MODP*=3; if(MODP>9000000000000000000ULL){fprintf(stderr,"MODP overflow\n");return 1;}
    MODM=1;for(int i=0;i<M;i++)MODM*=3;
    P3[0]=1;for(int i=1;i<64;i++)P3[i]=P3[i-1]*3%MODP;
    T2i[0]=1;for(int i=1;i<600;i++)T2i[i]=T2i[i-1]*2%MODP;
    INV2[0]=1;for(int i=1;i<600;i++)INV2[i]=invmod(T2i[i],MODP);
    hist=calloc(MODM,sizeof(u64));
    // recursion needs U at precision MODP -- rewrite Ubase inline at full precision
    // simpler: recompute inside emit with full MODP -- patch: store Ufull
    fprintf(stderr,"need full-precision U; rewriting\n");
    return 0;
}
