// Test: is total bridge memory distribution ~= convolution of independent edge memories?
// Also extract ladder-segment structure of the left edge.
#include <bits/stdc++.h>
using namespace std;

struct Sampler{
    int n,d;vector<int> mw;vector<vector<double>> bw;
    mt19937_64 rng;
    Sampler(int k,int d_):n(k-1),d(d_){
        double ALPHA=log2(3.0);
        mw.assign(n+2,0);
        for(int t=1;t<=n+1;t++)mw[t]=(int)floor(t/ALPHA)+1;
        bw.assign(n+1,vector<double>(d+2,0.0));
        bw[n][d]=1.0;
        for(int pos=n-1;pos>=0;pos--){
            for(int w=0;w<=d;w++){
                double v=0;
                if(w>=mw[pos+1])v+=bw[pos+1][w];
                if(w+1<=d&&w+1>=mw[pos+1])v+=bw[pos+1][w+1];
                bw[pos][w]=v;
            }
            double mx=0;for(int w=0;w<=d;w++)mx=max(mx,bw[pos][w]);
            if(mx>0)for(int w=0;w<=d;w++)bw[pos][w]/=mx;
        }
        rng.seed(777);
    }
    // sample path; return vector of (pos,weight_before) at one-positions
    vector<pair<int,int>> sample(){
        vector<pair<int,int>> ones;
        int pos=0,w=0;
        while(pos<n){
            double zmass=(w>=mw[pos+1])?bw[pos+1][w]:0.0;
            double omass=(w+1<=d&&w+1>=mw[pos+1])?bw[pos+1][w+1]:0.0;
            double tot=zmass+omass;
            if(tot<=0)break;
            double u=(double)rng()/(double)UINT64_MAX;
            int bit=(u<omass/tot)?1:0;
            if(bit){ones.push_back({pos,w});w++;}
            pos++;
        }
        return ones;
    }
};
static inline double inc(int pos,int w){return exp(pos*log(2.0)-w*log(3.0));}

int main(int argc,char**argv){
    int k=argc>1?atoi(argv[1]):4701;
    int d=argc>2?atoi(argv[2]):2966;
    int nsamp=argc>3?atoi(argv[3]):30000;
    Sampler S(k,d);
    int n=S.n;
    vector<double> totals,lefts,rights;
    // heights: track full path for ladder analysis of first 300 steps
    double meanL=0,meanR=0;
    for(int i=0;i<nsamp;i++){
        auto ones=S.sample();
        double tot=0,lm=0,rm=0;
        for(auto&pr:ones){
            double v=inc(pr.first,pr.second);
            tot+=v;
            if(pr.first<n/2)lm+=v;else rm+=v;
        }
        totals.push_back(tot);lefts.push_back(lm);rights.push_back(rm);
        meanL+=lm/nsamp;meanR+=rm/nsamp;
    }
    // independent convolution: pair left of sample i with right of sample (i+offset)
    vector<double> conv;
    mt19937 rng2(999);
    for(int i=0;i<nsamp;i++){
        int j=(i+13011)%nsamp;
        conv.push_back(lefts[i]+rights[j]);
    }
    auto qs=[](vector<double> a){
        sort(a.begin(),a.end());
        int m=a.size();
        vector<double> out;
        for(double q:{0.1,0.25,0.5,0.75,0.9,0.95,0.99})out.push_back(a[(int)(q*m)]);
        double mu=0,v=0;for(double x:a)mu+=x/m;
        for(double x:a)v+=(x-mu)*(x-mu)/m;
        printf("mean=%.4f var=%.4f q10=%.3f q25=%.3f q50=%.3f q75=%.3f q90=%.3f q95=%.3f q99=%.3f\n",
            mu,v,out[0],out[1],out[2],out[3],out[4],out[5],out[6]);
    };
    printf("k=%d n=%d meanL=%.4f meanR=%.4f (halves)\n",k,n,meanL,meanR);
    printf("total:  ");qs(totals);
    printf("L+Rindep:");qs(conv);
    printf("left:   ");qs(lefts);
    printf("right:  ");qs(rights);

    // empirical characteristics at frequency 1/27
    double ctr=0,cti=0,clr=0,cli=0,crr=0,cri=0;
    for(int i=0;i<nsamp;i++){
        double a=-2.0*acos(-1.0)*totals[i]/27.0;ctr+=cos(a)/nsamp;cti+=sin(a)/nsamp;
        a=-2.0*acos(-1.0)*lefts[i]/27.0;clr+=cos(a)/nsamp;cli+=sin(a)/nsamp;
        a=-2.0*acos(-1.0)*rights[i]/27.0;crr+=cos(a)/nsamp;cri+=sin(a)/nsamp;
    }
    double prr=clr*crr-cli*cri,pri=clr*cri+cli*crr;
    printf("char total=(%.5f,%.5f) abs=%.5f\n",ctr,cti,hypot(ctr,cti));
    printf("charL*charR=(%.5f,%.5f) abs=%.5f\n",prr,pri,hypot(prr,pri));
    printf("charL abs=%.5f charR abs=%.5f\n",hypot(clr,cli),hypot(crr,cri));
    printf("ratio abs=%.4f\n",hypot(ctr,cti)/hypot(prr,pri));
    return 0;
}
