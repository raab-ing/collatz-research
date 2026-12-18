// Sample uniform positive bridges exactly via forward-backward weights.
// Measure: edge vs proportional-middle memory contributions and correlations.
#include <bits/stdc++.h>
using namespace std;

int main(int argc,char**argv){
    int k=argc>1?atoi(argv[1]):2593;
    int d=argc>2?atoi(argv[2]):1636;
    int nsamp=argc>3?atoi(argv[3]):100000;
    int n=k-1;
    double ALPHA=log2(3.0);
    vector<int> mw(n+2,0);
    for(int t=1;t<=n+1;t++)mw[t]=(int)floor(t/ALPHA)+1;
    // forward probabilities (normalized at each step, stay positive conditioning)
    vector<vector<double>> fw(n+1,vector<double>(d+2,0.0));
    fw[0][0]=1.0;
    for(int pos=1;pos<=n;pos++){
        double tot=0;
        for(int w=0;w<=d+1;w++){
            double v=0;
            if(w<=(int)d+1){
                if(w>=mw[pos]&&w-0<=d+1){} // zero bit keeps w
            }
            // from zero bit: previous weight w at pos-1 valid
            if(fw[pos-1][w]>0 && w>=mw[pos])v+=0.5*fw[pos-1][w];
            if(w>0&&fw[pos-1][w-1]>0&&w>=mw[pos])v+=0.5*fw[pos-1][w-1];
            fw[pos][w]=v;tot+=v;
        }
        if(tot>0)for(int w=0;w<=d+1;w++)fw[pos][w]/=tot;
    }
    // backward completion weights: number of positive completions from (pos,w) to (n,d)
    vector<vector<double>> bw(n+1,vector<double>(d+2,0.0));
    bw[n][d]=1.0;
    for(int pos=n-1;pos>=0;pos--){
        for(int w=0;w<=d;w++){
            double v=0;
            // append zero: weight w at pos+1 must be valid
            if(w>=mw[pos+1])v+=bw[pos+1][w];
            // append one: weight w+1
            if(w+1<=d&&w+1>=mw[pos+1])v+=bw[pos+1][w+1];
            bw[pos][w]=v;
        }
        // normalize each column slice to avoid overflow: scale whole array
        double mx=0;for(int w=0;w<=d;w++)mx=max(mx,bw[pos][w]);
        if(mx>0)for(int w=0;w<=d;w++)bw[pos][w]/=mx;
    }
    mt19937_64 rng(12345);
    double scale=pow(2.0,-(k-d*ALPHA))*pow(2.0,0); // not needed; increment computed directly
    (void)scale;
    vector<double> mems,lefts,rights,mids;
    double sumL=0,sumR=0,sumM=0,sumT=0,sumT2=0;
    double sumLR=0,sumL2=0,sumR2=0;
    for(int s=0;s<nsamp;s++){
        int pos=0,w=0;
        double mem=0,lm=0,rm=0,mm=0;
        while(pos<n){
            double zmass=(w>=mw[pos+1])?bw[pos+1][w]:0.0;
            double omass=(w+1<=d&&w+1>=mw[pos+1])?bw[pos+1][w+1]:0.0;
            double tot=zmass+omass;
            if(tot<=0)break;
            double u=(double)rng()/(double)UINT64_MAX;
            int bit=(u<omass/tot)?1:0;
            if(bit){
                double inc=exp(pos*log(2.0)-w*log(3.0));
                mem+=inc;
                if(pos<n/4)lm+=inc;
                else if(pos>=n-n/4)rm+=inc;
                else mm+=inc;
                w++;
            }
            pos++;
        }
        mems.push_back(mem);lefts.push_back(lm);rights.push_back(rm);mids.push_back(mm);
        sumT+=mem;sumT2+=mem*mem;sumL+=lm;sumR+=rm;sumM+=mm;
        sumLR+=lm*rm;sumL2+=lm*lm;sumR2+=rm*rm;
    }
    double mT=sumT/nsamp,mL=sumL/nsamp,mR=sumR/nsamp,mM=sumM/nsamp;
    double vT=sumT2/nsamp-mT*mT;
    double cov=sumLR/nsamp-mL*mR;
    double vL=sumL2/nsamp-mL*mL,vR=sumR2/nsamp-mR*mR;
    printf("k=%d n=%d samples=%d\n",k,n,nsamp);
    printf("mean total=%.5f left(q1)=%.5f mid(half)=%.5f right(q4)=%.5f  midfrac=%.4f\n",mT,mL,mM,mR,mM/mT);
    printf("var total=%.4f  corr(left,right)=%.4f\n",vT,cov/sqrt(max(1e-12,vL*vR)));
    sort(mems.begin(),mems.end());
    printf("total quantiles: 50%%=%.3f 90%%=%.3f 99%%=%.3f max=%.1f\n",mems[nsamp/2],mems[(int)(nsamp*0.9)],mems[(int)(nsamp*0.99)],mems[nsamp-1]);
    sort(mids.begin(),mids.end());
    printf("mid quantiles: 50%%=%.4f 90%%=%.4f 99%%=%.4f\n",mids[nsamp/2],mids[(int)(nsamp*0.9)],mids[(int)(nsamp*0.99)]);
    return 0;
}
