// the density-cost function: distribution of orbit odd-density across seeds.
// compare high-density tail with Bernoulli cost D(rho||1/2).
// THE question: is anomalous density cheaper than iid for real orbits?
#include <stdio.h>
#include <math.h>
int main(){
    long long lo=(1LL<<19)+1, hi=1LL<<20;
    // measure density over FIXED window: first 60 bits of each orbit (exogenous-ish)
    static long long hist[61]={0};
    long long pool=0;
    for(long long seed=lo;seed<hi;seed+=2){
        unsigned long long x=seed;
        int odds=0;
        for(int t=0;t<60;t++){
            if(x==1)break;
            int b=x&1;
            odds+=b;
            x = b? (3*x+1)/2 : x/2;
        }
        hist[odds]++;
        pool++;
    }
    printf("odd-count in first 60 bits: tail vs Bernoulli prediction\n");
    printf("odds  density  count    log2(1/frac)  Bernoulli cost  ratio\n");
    long long cum=0;
    for(int k=60;k>=30;k--){
        cum+=hist[k];
        if(cum==0)continue;
        double fr=(double)cum/pool;
        if(fr==0)continue;
        double rho=k/60.0;
        // Bernoulli tail cost approx in bits: exact binomial tail
        // compute sum_{j>=k} C(60,j)/2^60 — use logs
        double lp=0;
        // cheap: compare measured with binomial via normal approx skipped; do exact
        double bcost=0;
        {
            // exact binomial tail log2
            static double logfact[61]={0};
            if(logfact[2]==0){for(int i=1;i<=60;i++)logfact[i]=logfact[i-1]+log2(i);}
            double ls=0; double mx=-1e18; double terms[61]; int nt=0;
            for(int j=k;j<=60;j++){
                terms[nt++]=logfact[60]-logfact[j]-logfact[60-j]-60;
                if(terms[nt-1]>mx)mx=terms[nt-1];
            }
            double s=0; for(int i=0;i<nt;i++)s+=pow(2.0,terms[i]-mx);
            bcost=-(mx+log2(s));
        }
        printf(" %2d   %.3f  %8lld  %7.2f        %7.2f       %.3f\n",k,rho,cum,log2(1/fr),bcost,log2(1/fr)/bcost);
    }
    return 0;
}
