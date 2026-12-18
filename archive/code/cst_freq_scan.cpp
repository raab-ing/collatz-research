#include <bits/stdc++.h>
using namespace std;
struct Sampler{
    int n,d;vector<int> mw;vector<vector<double>> bw;mt19937_64 rng;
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
        rng.seed(4242);
    }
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
int main(int argc,char**argv){
    int k=argc>1?atoi(argv[1]):4701;
    int d=argc>2?atoi(argv[2]):2966;
    int nsamp=argc>3?atoi(argv[3]):20000;
    Sampler S(k,d);
    int n=S.n;
    vector<double> freqs;
    for(int j=1;j<=6;j++)freqs.push_back(1.0/pow(3.0,j));
    int F=freqs.size();
    vector<double> tR(F,0),tI(F,0),lR(F,0),lI(F,0),rR(F,0),rI(F,0);
    double pi2=2.0*acos(-1.0);
    for(int i=0;i<nsamp;i++){
        auto ones=S.sample();
        double lm=0,rm=0;
        for(auto&pr:ones){
            double v=exp(pr.first*log(2.0)-pr.second*log(3.0));
            if(pr.first<n/2)lm+=v;else rm+=v;
        }
        double tot=lm+rm;
        for(int f=0;f<F;f++){
            double wv=pi2*freqs[f];
            double a=wv*tot;tR[f]+=cos(a)/nsamp;tI[f]-=sin(a)/nsamp;
            a=wv*lm;lR[f]+=cos(a)/nsamp;lI[f]-=sin(a)/nsamp;
            a=wv*rm;rR[f]+=cos(a)/nsamp;rI[f]-=sin(a)/nsamp;
        }
    }
    printf("freq     |total|    |left|     |right|    |LxR|      ratio\n");
    for(int f=0;f<F;f++){
        double at=hypot(tR[f],tI[f]),al=hypot(lR[f],lI[f]),ar=hypot(rR[f],rI[f]);
        printf("1/%-6d %.6f   %.6f   %.6f   %.6f   %.4f\n",(int)round(pow(3.0,f+1)),at,al,ar,al*ar,at/(al*ar));
    }
    return 0;
}
