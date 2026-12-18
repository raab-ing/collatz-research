#include <bits/stdc++.h>
using namespace std;

// Numerical evidence scan for marginal prefix additive-memory characteristics.
// Positivity thresholds are exact integers supplied by Python; the Fourier DP
// itself is floating-point evidence, not a proof certificate.

int main(int argc,char**argv){
    ios::sync_with_stdio(false);
    ifstream in(argc>1?argv[1]:"data/memory-family-input.txt");
    if(!in){cerr<<"missing input\n";return 1;}
    int maxLen,maxWeight;
    in>>maxLen>>maxWeight;
    vector<int> minw(maxLen+2);
    for(int &x:minw)in>>x;
    int nr;in>>nr;
    vector<pair<int,int>> records(nr);
    for(auto &p:records)in>>p.first>>p.second;

    const int SMAX=30;
    map<int,vector<pair<int,int>>> targets; // prefix length -> (k,s)
    for(auto [k,d]:records){
        for(int s=3;s<=SMAX;s++){
            int L=k-1-s;
            if(L>=1&&L<=maxLen)targets[L].push_back({k,s});
        }
    }

    vector<double> cnt(maxWeight+2,0.0), re(maxWeight+2,0.0), im(maxWeight+2,0.0), mom(maxWeight+2,0.0),mom2(maxWeight+2,0.0);
    vector<double> ncnt(maxWeight+2,0.0), nre(maxWeight+2,0.0), nim(maxWeight+2,0.0), nmom(maxWeight+2,0.0),nmom2(maxWeight+2,0.0);
    cnt[0]=1.0;re[0]=1.0;
    const double ln2=log(2.0),ln3=log(3.0),twopi=2.0*acos(-1.0);

    string outname=argc>2?argv[2]:"data/cst-memory-family-scan.csv";
    ofstream out(outname);
    out<<"length,gap_sum,prefix_length,prefix_weight,char_real,char_imag,char_abs,phase_over_pi,exact_weight_probability,memory_mean,memory_second,memory_variance\n";

    for(int pos=0;pos<maxLen;pos++){
        int npos=pos+1;
        fill(ncnt.begin(),ncnt.end(),0.0);
        fill(nre.begin(),nre.end(),0.0);
        fill(nim.begin(),nim.end(),0.0);
        fill(nmom.begin(),nmom.end(),0.0);
        fill(nmom2.begin(),nmom2.end(),0.0);
        int mw=minw[npos];
        double posln2=pos*ln2;
        // weight cannot exceed npos, so bound the loop sharply.
        int wupper=min(maxWeight,npos+1);
        for(int w=0;w<=wupper;w++){
            double c=cnt[w];
            if(c==0.0)continue;
            double fr=re[w],fi=im[w],mo=mom[w],mo2=mom2[w];
            if(w>=mw){
                ncnt[w]+=c;nre[w]+=fr;nim[w]+=fi;nmom[w]+=mo;nmom2[w]+=mo2;
            }
            int nw=w+1;
            if(nw<=maxWeight&&nw>=mw){
                double increment=exp(posln2-w*ln3);
                double angle=-twopi*increment/27.0;
                double ca=cos(angle),sa=sin(angle);
                ncnt[nw]+=c;
                nre[nw]+=fr*ca-fi*sa;
                nim[nw]+=fr*sa+fi*ca;
                nmom[nw]+=mo+increment*c;
                nmom2[nw]+=mo2+2.0*increment*mo+increment*increment*c;
            }
        }
        double total=0.0;
        for(double x:ncnt)total+=x;
        double inv=total?1.0/total:0.0;
        for(int w=0;w<=maxWeight;w++){
            cnt[w]=ncnt[w]*inv;re[w]=nre[w]*inv;im[w]=nim[w]*inv;mom[w]=nmom[w]*inv;mom2[w]=nmom2[w]*inv;
        }

        auto it=targets.find(npos);
        if(it!=targets.end()){
            for(auto [k,s]:it->second){
                int d=-1;
                for(auto [kk,dd]:records)if(kk==k){d=dd;break;}
                int w0=d-2;
                double prob=cnt[w0];
                double cr=re[w0]/prob,ci=im[w0]/prob;
                double ca=hypot(cr,ci),ph=atan2(ci,cr)/acos(-1.0);
                double mean=prob?mom[w0]/prob:numeric_limits<double>::quiet_NaN();
                double second=prob?mom2[w0]/prob:numeric_limits<double>::quiet_NaN();
                double variance=second-mean*mean;
                out<<k<<','<<s<<','<<npos<<','<<w0<<','
                   <<setprecision(15)<<cr<<','<<ci<<','<<ca<<','<<ph<<','<<prob<<','<<mean<<','<<second<<','<<variance<<endl;
            }
        }
    }
    cerr<<"wrote "<<outname<<"\n";
    return 0;
}
