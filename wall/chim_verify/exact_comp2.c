// MATCHED-SELECTION COMPARISON: real h18 exact enumeration vs iid model,
// both conditioned on len>=78 identically. compounding structure compared
// apples-to-apples: selection acts on both, residual ratio is structural.
#include <stdio.h>
#include <math.h>
#include <omp.h>
static unsigned long long rngs[256];
static inline unsigned long long xr(int t){ rngs[t]^=rngs[t]<<13;rngs[t]^=rngs[t]>>7;rngs[t]^=rngs[t]<<17; return rngs[t];}
double UP=0.584962500721156;
typedef struct{double c1,c2,c3,c12,c23,c123,tot;} S;
static void stats(unsigned char*b,S*s){
    int d1=0,d2=0,d3=0;
    for(int j=18;j<38;j++)d1+=b[j];
    for(int j=38;j<58;j++)d2+=b[j];
    for(int j=58;j<78;j++)d3+=b[j];
    int a=d1>=11,bb=d2>=11,c=d3>=11;
    s->c1+=a;s->c2+=bb;s->c3+=c;s->c12+=a&&bb;s->c23+=bb&&c;s->c123+=a&&bb&&c;s->tot+=1;
}
int main(){
    for(int i=0;i<256;i++)rngs[i]=88172645463325252ULL+i*7919;
    S R={0},M={0};
    // real exact
    long long base=(1LL<<18);
    #pragma omp parallel for schedule(dynamic,4096)
    for(long long i=0;i<(1LL<<17);i++){
        unsigned long long x=base+2*i+1;
        unsigned char bits[78]; int len=0;
        while(x!=1 && len<78){int b=x&1;bits[len++]=b;x=b?(3*x+1)/2:x/2;}
        if(len<78)continue;
        S l={0}; stats(bits,&l);
        #pragma omp critical
        {R.c1+=l.c1;R.c2+=l.c2;R.c3+=l.c3;R.c12+=l.c12;R.c23+=l.c23;R.c123+=l.c123;R.tot+=l.tot;}
    }
    // iid model — huge Monte Carlo, same conditioning
    long long NM=40000000;
    #pragma omp parallel for schedule(dynamic,65536)
    for(long long i=0;i<NM;i++){
        int tid=omp_get_thread_num();
        double L=18.5; unsigned char bm[78]; int lm=0;
        while(L>0 && lm<78){int b=(xr(tid)&1);bm[lm++]=b;L+=b?UP:-1.0;}
        if(lm<78)continue;
        S l={0}; stats(bm,&l);
        #pragma omp critical
        {M.c1+=l.c1;M.c2+=l.c2;M.c3+=l.c3;M.c12+=l.c12;M.c23+=l.c23;M.c123+=l.c123;M.tot+=l.tot;}
    }
    printf("survivors: real %.0f  model %.0f (of %lld)\n\n",R.tot,M.tot,NM);
    printf("            P(W1)    P(W2)    P(W3)   P(W2|W1)  P(W3|W12)\n");
    printf("real        %.4f   %.4f   %.4f    %.4f     %.4f\n",
        R.c1/R.tot,R.c2/R.tot,R.c3/R.tot,R.c12/R.c1,R.c123/R.c12);
    printf("model       %.4f   %.4f   %.4f    %.4f     %.4f\n",
        M.c1/M.tot,M.c2/M.tot,M.c3/M.tot,M.c12/M.c1,M.c123/M.c12);
    printf("ratio R/M   %.3f    %.3f    %.3f     %.3f      %.3f\n",
        (R.c1/R.tot)/(M.c1/M.tot),(R.c2/R.tot)/(M.c2/M.tot),(R.c3/R.tot)/(M.c3/M.tot),
        (R.c12/R.c1)/(M.c12/M.c1),(R.c123/R.c12)/(M.c123/M.c12));
    return 0;
}
