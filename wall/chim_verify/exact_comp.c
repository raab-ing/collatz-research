// EXACT ENUMERATION: all 2^18 seeds in [2^18,2^19), odd seeds only.
// windows W1=[18,38), W2=[38,58), W3=[58,78) — all in uncontrolled region.
// count seeds with density >= 0.55 in each window-combo. compare with
// binomial-independent prediction. NO sampling noise, minimal censoring.
#include <stdio.h>
#include <math.h>
#include <omp.h>
#define H 18
#define W 20
int main(){
    // counts: for each window, number of seeds with density>=0.55 (11+ odds in 20)
    // joint counts for consecutive windows. positions up to 78 — need len>=78.
    static double c1,c2,c3,c12,c23,c123,tot,alive78;
    long long N=(1LL<<H); // seeds 2^18 + 2i, odd offsets
    long long base=(1LL<<H);
    #pragma omp parallel for schedule(dynamic,4096)
    for(long long i=0;i<N/2;i++){
        unsigned long long x=base+2*i+1; // odd seeds in shell
        unsigned char bits[80]; int len=0;
        while(x!=1 && len<78){int b=x&1;bits[len++]=b;x=b?(3*x+1)/2:x/2;}
        if(len<78)continue;
        int d1=0,d2=0,d3=0;
        for(int j=18;j<38;j++)d1+=bits[j];
        for(int j=38;j<58;j++)d2+=bits[j];
        for(int j=58;j<78;j++)d3+=bits[j];
        int a=d1>=11,b=d2>=11,c=d3>=11;
        double l1=a,l2=b,l3=c,l12=a&&b,l23=b&&c,l123=a&&b&&c,lt=1;
        #pragma omp critical
        {c1+=l1;c2+=l2;c3+=l3;c12+=l12;c23+=l23;c123+=l123;tot+=lt;}
    }
    // binomial prediction: P(density>=0.55 in 20) = P(Bin(20,.5)>=11)
    double p1=0; for(int k=11;k<=20;k++){double bc=1;for(int j=0;j<k;j++)bc*=(20-j)/(double)(k-j);p1+=bc*pow(0.5,20);}
    printf("seeds fully alive through position 78: %.0f (of %lld odd seeds in shell)\n",tot,N/2);
    printf("P(density>=0.55 in 20 bits) iid prediction: %.5f\n\n",p1);
    printf("window  real-rate   iid-pred   ratio\n");
    printf(" W1     %.5f     %.5f    %.3f\n",c1/tot,p1,(c1/tot)/p1);
    printf(" W2     %.5f     %.5f    %.3f\n",c2/tot,p1,(c2/tot)/p1);
    printf(" W3     %.5f     %.5f    %.3f\n",c3/tot,p1,(c3/tot)/p1);
    printf("\njoint (independence predicts p1^2=%.5f, p1^3=%.6f):\n",p1*p1,p1*p1*p1);
    printf(" W1&W2    %.5f   ratio vs indep %.3f   vs real-cond %.3f\n",
        c12/tot,(c12/tot)/(p1*p1),(c12/tot)/((c1/tot)*(c2/tot)));
    printf(" W2&W3    %.5f   ratio vs indep %.3f   vs real-cond %.3f\n",
        c23/tot,(c23/tot)/(p1*p1),(c23/tot)/((c2/tot)*(c3/tot)));
    printf(" W1&W2&W3 %.6f  ratio vs indep %.3f\n",c123/tot,(c123/tot)/(p1*p1*p1));
    printf("\nconditional inflation persistence: P(W2|W1)=%.4f  P(W3|W1&W2)=%.4f\n",
        c1>0?c12/c1:0,c12>0?c123/c12:0);
    printf("iid-conditional would be %.4f each; ratio %.3f / %.3f\n",
        p1,p1>0?(c12/c1)/p1:0,p1>0?(c123/c12)/p1:0);
    return 0;
}
