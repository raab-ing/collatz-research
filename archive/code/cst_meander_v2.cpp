#include <cstdio>
#include <vector>
#include <cmath>
#include <complex>
#include <map>
#include <iostream>
#include <fstream>
#include <sstream>
using namespace std;
// Meander memory DP v2: exact Cesaro-extracted harmonic ratios from table.
// Transition probabilities use tabulated ratios where available; linear
// asymptotic beyond (proven irrelevant). No splice inside memory band.
int main(int argc,char**argv){
    int T=argc>1?atoi(argv[1]):2000;
    double alpha=log2(3.0),beta=alpha-1.0,rho=1.0/alpha;
    // load ratio table keyed by (u,d)
    map<pair<int,int>,pair<double,double>> tab;
FILE*in=fopen("data/cst-harmonic-cesaro-table.csv","r");
    if(!in){puts("table missing");return 1;}
    char buf[256];
    if(!fgets(buf,256,in)){puts("empty table");return 1;}
    int nload=0;
    while(fgets(buf,256,in)){
        int u,d;double h,rup,rdn,sd;
        if(sscanf(buf,"%d,%d,%lf,%lf,%lf,%lf",&u,&d,&h,&rup,&rdn,&sd)==6){
            tab[{u,d}]={rup,rdn};
            nload++;
        }
    }
    fclose(in);
    printf("loaded %d ratio states\n",nload);
    // transition prob lookup: given state (u,d), return pup,pdn meander weights
    // P(x,x+beta) = rho * V(x+beta)/V(x) = rho * rup ; normalize if needed.
    // fallback asymptotic: ratios from V=h+0.51
    auto getratios=[&](int u,int d,double&rup,double&rdn)->bool{
        auto it=tab.find({u,d});
        if(it!=tab.end()){rup=it->second.first;rdn=it->second.second;return true;}
        return false;
    };
    int N=T+3;
    vector<double> m(N,0.0),mn(N,0.0),M1(N,0.0),M1n(N,0.0);
    vector<complex<double>> F(N,0.0),Fn(N,0.0);
    double theta=2*M_PI/27.0;
    m[1]=1.0;F[1]=1.0;M1[1]=0.0;
    printf("t     mass      |char|   arg/pi   meanY\n");
    int ntab=0,nfb=0;
    for(int t=1;t<T;t++){
        fill(mn.begin(),mn.end(),0.0);
        fill(Fn.begin(),Fn.end(),complex<double>(0,0));
        fill(M1n.begin(),M1n.end(),0.0);
        for(int u=0;u<=t;u++){
            if(m[u]==0.0)continue;
            int d=t-u;
            double h=u*beta-d;
            if(h<=1e-12)continue;
            double rup,rdn;
            if(getratios(u,d,rup,rdn))ntab++;
            else{
                nfb++;
                double c=0.51;
                rup=(h+beta+c)/(h+c);
                rdn=(h-1.0+c)>0?(h-1.0+c)/(h+c):0.0;
            }
            double pup=rho*rup;
            double pdn=(1-rho)*rdn;
            if(h-1.0<=1e-12)pdn=0.0;
            if(h+beta<=1e-12)pup=0.0;
            if(pdn<0)pdn=0.0;
            if(pup<0)pup=0.0;
            double tot=pup+pdn;
            if(tot<=0)continue;
            pup/=tot;pdn/=tot;
            double gup=pow(2.0,-(h+beta));
            complex<double> phup=exp(complex<double>(0,theta*gup));
            mn[u+1]+=m[u]*pup;
            Fn[u+1]+=F[u]*(double)pup*phup;
            M1n[u+1]+=(M1[u]+m[u]*gup)*pup;
            double gdn=pow(2.0,-(h-1.0));
            complex<double> phdn=exp(complex<double>(0,theta*gdn));
            mn[u]+=m[u]*pdn;
            Fn[u]+=F[u]*(double)pdn*phdn;
            M1n[u]+=(M1[u]+m[u]*gdn)*pdn;
        }
        swap(m,mn);swap(F,Fn);swap(M1,M1n);
        if((t+1)%200==0||(t+1)==T){fflush(stdout);
            double mass=0,m1=0;complex<double> fc=0;
            for(int uu=0;uu<=t+1;uu++){mass+=m[uu];fc+=F[uu];m1+=M1[uu];}
            complex<double> chr=fc/mass;
            printf("%4d  %.6f  %.5f  %+.4f  %.4f\n",t+1,mass,abs(chr),arg(chr)/M_PI,m1/mass);
        }
    }
    printf("table-hit fraction: %.3f\n",(double)ntab/(ntab+nfb));
    return 0;
}
