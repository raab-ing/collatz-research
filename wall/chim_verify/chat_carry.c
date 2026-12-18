// chat_carry.c — measure carry-chain length distribution in U unwind additions
// U_{suff_j} = floor(U_{suff_{j+1}}/3^{a_j}) + beta_j  (mod 3^{P_j})
// carry run at a prepend = # consecutive low trits where v+beta wrapped (>=3^p)
// i.e. largest r: (v mod 3^r + beta mod 3^r) >= 3^r  -- carry propagates r trits up
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128;
typedef unsigned long long u64;
static int A,M;
static u128 MODP,P3[80],INV2[800];
static long long cnt=0, prep=0;
static u64 carryhist[80];   // carryhist[r] = # additions with carry-run == r (r capped)
static int comp[80],curlen;
static u128 mulmod(u128 a,u128 b,u128 m){u128 r=0;a%=m;while(b){if(b&1){r+=a;if(r>=m)r-=m;}a+=a;if(a>=m)a-=m;b>>=1;}return r;}
static u128 Ubase(int a,int S){
    int PS=M+S; u128 modPS=P3[PS],modP=P3[PS-a],Pa=P3[a];
    u128 p2s=1; for(int i=0;i<a;i++){p2s+=p2s;if(p2s>=modPS)p2s-=modPS;}
    u128 p3s=P3[a]%modPS;
    u128 numv=(p3s>=p2s?p3s-p2s:modPS+p3s-p2s);
    u128 inv=INV2[1+a]%modPS;
    u128 chat=mulmod(numv,inv,modPS);
    u128 cmod=chat%Pa;
    u128 diff=(chat>=cmod?chat-cmod:modPS+chat-cmod);
    u128 spill=diff/Pa;
    u128 B=INV2[a+2]%modP; B=B?modP-B:0;
    return (spill+B)%modP;
}
// carry run of x+y mod 3^P : largest r<=P with (x mod 3^r + y mod 3^r) >= 3^r
static int carryrun(u128 x,u128 y,int P){
    // binary search / incremental: find largest r s.t. (x%3^r + y%3^r) >= 3^r
    // note x+y mod 3^P = (x%3^r+y%3^r) mod 3^r + 3^r*(carry into r)
    // carry into position r happened iff (x mod 3^r)+(y mod 3^r) >= 3^r
    int lo=0,hi=P;
    while(lo<hi){int mid=(lo+hi+1)/2; u128 m=P3[mid]; u128 s=(x%m+y%m); if(s>=m)lo=mid;else hi=mid-1;}
    return lo;
}
static void emit(){
    int k=curlen,S=0;
    for(int i=0;i<k;i++)S+=comp[i];
    u128 U=Ubase(comp[k-1],S);
    int suffsum=comp[k-1];
    for(int j=k-2;j>=0;j--){
        int aj=comp[j];
        int Pnext=M+S-suffsum;
        u128 v=U/P3[aj];
        int Ej=k-j+1+suffsum+aj;
        int Pj=Pnext-aj;
        u128 modJ=P3[Pj];
        u128 beta=INV2[Ej]%modJ;
        // carry run of v+beta (both < modJ)
        int cr=carryrun(v,beta,Pj);
        if(cr>=80)cr=79;
        carryhist[cr]++; prep++;
        U=(v+beta)%modJ;
        suffsum+=aj;
    }
    cnt++;
}
static void rec(int rem){if(rem==0){emit();return;}for(int x=2;x<=rem;x++){comp[curlen++]=x;rec(rem-x);curlen--;}}
int main(int argc,char**argv){
    A=atoi(argv[1]);M=atoi(argv[2]);
    if(M+A>78)return 1;
    MODP=1;for(int i=0;i<M+A;i++)MODP*=3;
    P3[0]=1;for(int i=1;i<80;i++)P3[i]=P3[i-1]*3;
    u128 inv2=(MODP+1)/2;
    INV2[0]=1;for(int i=1;i<800;i++)INV2[i]=mulmod(INV2[i-1],inv2,MODP);
    for(int s=2;s<=A;s++){curlen=0;rec(s);}
    printf("A=%d M=%d comps=%lld prepends=%lld\n",A,M,cnt,prep);
    printf("carry-run distribution (r:count frac):\n");
    for(int r=0;r<30;r++){
        if(!carryhist[r])break;
        printf(" r=%2d %10lld  %.5f\n",r,carryhist[r],(double)carryhist[r]/(double)prep);
    }
    // tail mass beyond 29
    long long tail=0; for(int r=30;r<80;r++)tail+=carryhist[r];
    printf(" r>=30: %lld (%.2e)\n",tail,(double)tail/(double)prep);
    return 0;
}
