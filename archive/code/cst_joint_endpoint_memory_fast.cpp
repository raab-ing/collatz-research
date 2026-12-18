#include <bits/stdc++.h>
using namespace std;

static int pow2mod27(int exponent){
    int e=exponent%18;
    if(e<0)e+=18;
    int out=1;
    for(int i=0;i<e;i++) out=(out*2)%27;
    return out;
}

int main(int argc,char**argv){
    int max_length=2593;
    if(argc>1) max_length=atoi(argv[1]);
    double memory_scale=1.0;
    if(argc>2) memory_scale=atof(argv[2]);
    const long double alpha=log2l(3.0L);
    const double log2v=log(2.0), log3v=log(3.0);
    vector<pair<int,int>> targets={
        {27,17},{46,29},{65,41},{149,94},{233,147},{317,200},
        {401,253},{485,306},{1539,971},{2593,1636},{3647,2301},{4701,2966}
    };
    targets.erase(remove_if(targets.begin(),targets.end(),[&](auto p){return p.first>max_length;}),targets.end());
    int dmax=0;
    for(auto p:targets)dmax=max(dmax,p.second);
    int stride=18*18;
    int width=(dmax+1)*stride;
    vector<double> cnt(width,0.0), nc(width,0.0);
    vector<complex<double>> ff(width,complex<double>(0.0,0.0)), nf(width,complex<double>(0.0,0.0));
    auto idx=[&](int w,int a,int b){return (w*18+a)*18+b;};
    cnt[idx(2,0,1)]=1.0;
    double initial_memory=memory_scale*(1.0+2.0/3.0);
    ff[idx(2,0,1)]=polar(1.0,-2.0*M_PI*initial_memory/27.0);

    complex<double> endpoint_phase[18][18];
    for(int g1=0;g1<18;g1++)for(int g2=0;g2<18;g2++){
        int z=(14+3*pow2mod27(-(g1+1))+9*pow2mod27(-(g1+g2+1)))%27;
        endpoint_phase[g1][g2]=polar(1.0,2.0*M_PI*z/27.0);
    }

    cout<<setprecision(17);
    cout<<"length resonance_abs resonance_real resonance_imag states elapsed\n";
    auto started=chrono::steady_clock::now();
    int parent_length=max_length-1;
    for(int pos=2;pos<parent_length;pos++){
        int npos=pos+1;
        int minimum=(int)ceill((long double)npos/alpha-1e-16L);
        fill(nc.begin(),nc.end(),0.0);
        fill(nf.begin(),nf.end(),complex<double>(0.0,0.0));
        int wmax=min(pos,dmax);
        double logscale=pos*log2v;
        for(int w=0;w<=wmax;w++){
            int base=w*stride;
            for(int a=0;a<18;a++){
                for(int b=0;b<18;b++){
                    int id=base+a*18+b;
                    double c0=cnt[id];
                    if(c0==0.0) continue;
                    complex<double> fs=ff[id];
                    int aa=(a+1)%18;
                    if(w>=minimum){
                        int zid=(w*18+aa)*18+b;
                        nc[zid]+=c0;
                        nf[zid]+=fs;
                    }
                    int nw=w+1;
                    if(nw<=dmax&&nw>=minimum){
                        double inc=memory_scale*exp(logscale-w*log3v);
                        complex<double> phase=polar(1.0,-2.0*M_PI*inc/27.0);
                        int oid=(nw*18+0)*18+aa;
                        nc[oid]+=c0;
                        nf[oid]+=fs*phase;
                    }
                }
            }
        }
        double total=0.0;
        for(double x:nc)total+=x;
        double inv=1.0/total;
        for(size_t i=0;i<nc.size();i++){nc[i]*=inv;nf[i]*=inv;}
        cnt.swap(nc);
        ff.swap(nf);

        int length=npos+1;
        auto it=find_if(targets.begin(),targets.end(),[&](auto p){return p.first==length;});
        if(it!=targets.end()){
            int d=it->second;
            double inc=memory_scale*exp((length-1)*log2v-d*log3v);
            complex<double> memphase=polar(1.0,-2.0*M_PI*inc/27.0);
            complex<double> numerator(0.0,0.0);
            double denominator=0.0;
            int active=0;
            map<int,complex<double>> residue_memory;
            map<int,double> residue_count;
            for(int a=0;a<18;a++)for(int b=0;b<18;b++){
                int id=idx(d,a,b);
                double c0=cnt[id];
                if(c0==0.0)continue;
                active++;
                denominator+=c0;
                int g1=(a+1)%18,g2=b;
                int z=(14+3*pow2mod27(-(g1+1))+9*pow2mod27(-(g1+g2+1)))%27;
                numerator+=ff[id]*endpoint_phase[g1][g2];
                residue_memory[z]+=ff[id]*memphase;
                residue_count[z]+=c0;
            }
            complex<double> resonance=memphase*numerator/denominator;
            double elapsed=chrono::duration<double>(chrono::steady_clock::now()-started).count();
            cout<<length<<" "<<abs(resonance)<<" "<<resonance.real()<<" "<<resonance.imag()<<" "<<active<<" "<<elapsed<<"\n";
            if(length==485||length==1539||length==2593){
                for(auto const &entry:residue_count){
                    int z=entry.first;
                    double mass=entry.second/denominator;
                    complex<double> conditional=residue_memory[z]/entry.second;
                    cout<<"z "<<z<<" mass "<<mass<<" condmemabs "<<abs(conditional)
                        <<" condmemreal "<<conditional.real()<<" condmemimag "<<conditional.imag()<<endl;
                }
            }
        }
    }
}
