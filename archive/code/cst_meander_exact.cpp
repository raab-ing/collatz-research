#include <cstdio>
#include <vector>
#include <cmath>
#include <complex>
using namespace std;
// Exact meander memory characteristic + mean, checkpointed.
// states at time t: (u,d=t-u); arrays indexed by u (diagonal layout).
int main(int argc,char**argv){
    int T=argc>1?atoi(argv[1]):1000;
    double alpha=log2(3.0),beta=alpha-1.0,rho=1.0/alpha;
    // exact survival table (moderate depth) for harmonic ratios at low heights
    int TS=2500;
    int UM=TS+4,DM=TS+4;
    vector<vector<double>> S(UM,vector<double>(DM,0.0)),S2(UM,vector<double>(DM,0.0));
    vector<vector<char>> pos(UM,vector<char>(DM,0));
    for(int u=0;u<UM;u++)for(int d=0;d<DM;d++){
        double h=u*beta-d;
        pos[u][d]=h>1e-12;
        S[u][d]=pos[u][d]?1.0:0.0;
    }
    for(int r=1;r<=TS;r++){
        for(int u=0;u<UM;u++)for(int d=0;d<DM;d++){
            if(!pos[u][d]){S2[u][d]=0.0;continue;}
            double up=(u+1<UM)?S[u+1][d]:0.0;
            double dn=(d+1<DM)?S[u][d+1]:0.0;
            S2[u][d]=rho*up+(1-rho)*dn;
        }
        swap(S,S2);
    }
    double cinf=0.51; // linear asymptotic offset (ratios dominate; refined later)
    auto Vval=[&](double h,int u,int d)->double{
        if(h<=1e-12)return 0.0;
        if(u<UM&&d<DM&&h<8.0&&S[u][d]>0)return S[u][d];
        return h+cinf;
    };
    int N=T+3;
    vector<double> m(N,0.0),mn(N,0.0),M1(N,0.0),M1n(N,0.0);
    vector<complex<double>> F(N,0.0),Fn(N,0.0);
    double theta=2*M_PI/27.0;
    m[1]=1.0;F[1]=1.0;M1[1]=0.0;
    printf("t     mass      |char|   arg/pi   meanY\n");
    for(int t=1;t<T;t++){
        fill(mn.begin(),mn.end(),0.0);
        fill(Fn.begin(),Fn.end(),complex<double>(0,0));
        fill(M1n.begin(),M1n.end(),0.0);
        for(int u=0;u<=t;u++){
            if(m[u]==0.0)continue;
            int d=t-u;
            double h=u*beta-d;
            if(h<=1e-12)continue;
            double vc=Vval(h,u,d);
            if(vc<=0)continue;
            double vup=Vval(h+beta,u+1,d);
            double vdn=Vval(h-1,u,d+1);
            double pup=rho*vup/vc;
            double pdn=(1-rho)*vdn/vc;
            double tot=pup+pdn;
            if(tot<=0)continue;
            pup/=tot;pdn/=tot;
            // up -> (u+1,d): state index u+1 at t+1
            double gup=pow(2.0,-(h+beta));
            complex<double> phup=exp(complex<double>(0,theta*gup));
            mn[u+1]+=m[u]*pup;
            Fn[u+1]+=F[u]*(double)pup*phup;
            M1n[u+1]+=(M1[u]+m[u]*gup)*pup;
            // down -> (u,d+1): state index u at t+1
            double gdn=pow(2.0,-(h-1.0));
            complex<double> phdn=exp(complex<double>(0,theta*gdn));
            mn[u]+=m[u]*pdn;
            Fn[u]+=F[u]*(double)pdn*phdn;
            M1n[u]+=(M1[u]+m[u]*gdn)*pdn;
        }
        swap(m,mn);swap(F,Fn);swap(M1,M1n);
        if((t+1)%100==0||(t+1)==T||(t+1)<=100&&(t+1)%50==0){
            double mass=0,m1=0;complex<double> fc=0;

            for(int uu=0;uu<=t+1;uu++){mass+=m[uu];fc+=F[uu];m1+=M1[uu];}
            complex<double> chr=fc/mass;
            printf("%4d  %.6f  %.5f  %+.4f  %.4f\n",t+1,mass,abs(chr),arg(chr)/M_PI,m1/mass);
        }
    }
    return 0;
}
