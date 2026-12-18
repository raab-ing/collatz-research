#include <cstdio>
#include <vector>
#include <cstring>
#include <cmath>
using namespace std;
// Banded survival recursion, diagonal-layout arrays.
// height h(u,d)=u*beta-d; diagonal t=u+d: h=u*alpha-t, u in (t/alpha,(t+HB)/alpha)
// per diagonal store W slots starting at u0(t)=floor(t/alpha)-1.
// S_t[k] = survival value at (u0+k, t-u0-k). Rolling over recursion depth r.
int main(){
    double alpha=log2(3.0),beta=alpha-1.0,rho=1.0/alpha;
    double HB=14.0;
    int TMAX=15000;
    int W=14;
    // per diagonal arrays — rolling in r: cur[t][k],nxt[t][k]
    static double cur[15010][16],nxt[15010][16];
    for(int t=0;t<=TMAX+2;t++)for(int k=0;k<W;k++)cur[t][k]=1.0;
    // init: all band states survive 0 steps = 1 hmm — recursion builds depth
    // note: states outside band = 0 (killing) — boundary enforced by height test
    auto hval=[&](int t,int k)->double{
        int u0=(int)floor(t/alpha)-1;
        int u=u0+k,d=t-u;
        return u*beta-d;
    };
    int CP=500;
    for(int r=1;r<=TMAX;r++){
        // update states with u+d=t for t<=r — but efficient: t ranges 0..r
        for(int t=0;t<=r && t<=TMAX;t++){
            int u0=(int)floor(t/alpha)-1;
            for(int k=0;k<W;k++){
                int u=u0+k,d=t-u;
                double h=u*beta-d;
                if(d<0||h<=1e-12||h>=HB){nxt[t][k]=0.0;continue;}
                // up: (u+1,d) on diagonal t+1: its u0p=floor((t+1)/alpha)-1, k'=(u+1)-u0p
                int u0p=(int)floor((t+1)/alpha)-1;
                int ku=(u+1)-u0p;
                double up=0.0;
                if(ku>=0&&ku<W&&t+1<=TMAX+1)up=cur[t+1][ku];
                // down: (u,d+1) on diagonal t+1: k''=u-u0p
                int kd=u-u0p;
                double dn=0.0;
                if(kd>=0&&kd<W&&t+1<=TMAX+1)dn=cur[t+1][kd];
                nxt[t][k]=rho*up+(1-rho)*dn;
            }
        }
        // copy back only updated region
        for(int t=0;t<=r && t<=TMAX;t++)memcpy(cur[t],nxt[t],sizeof(double)*W);
        if(r==CP){
            printf("depth %d:\n",r);
            double probes[]={1.0,2.0,3.0,5.0,8.0,11.0};
            for(int pi=0;pi<6;pi++){
                double ph=probes[pi];
                // find best state at small coords — diagonal t~ height+weight structure
                double best=1e9;int bt=-1,bk=-1;
                for(int t=0;t<=600;t++){
                    int u0=(int)floor(t/alpha)-1;
                    for(int k=0;k<W;k++){
                        int u=u0+k,d=t-u;
                        if(d<0||u>300||d>300)continue;
                        double h=u*beta-d;
                        if(h>1e-12&&fabs(h-ph)<best){best=fabs(h-ph);bt=t;bk=k;}
                    }
                }
                if(bt<0)continue;
                int u0=(int)floor(bt/alpha)-1;
                int u=u0+bk,d=bt-u;
                double h=u*beta-d;
                double v=cur[bt][bk];
                int u0p=(int)floor((bt+1)/alpha)-1;
                double vup=cur[bt+1][(u+1)-u0p];
                double vdn=cur[bt+1][u-u0p];
                double pred=rho*vup+(1-rho)*vdn;
                printf("  h=%.4f: vup/v=%.6f vdn/v=%.6f resid=%.2e v=%.3e\n",
                       h,vup/v,vdn/v,fabs(v-pred)/(v+1e-300),v);
            }
            CP*=2;
        }
    }
    return 0;
}
