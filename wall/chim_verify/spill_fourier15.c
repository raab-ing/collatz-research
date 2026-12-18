#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef unsigned long long u64;
static u64 Tstep(u64 v){ return (v&1)?(3*v+1)/2:v/2; }
static int vpar(u64 R,int q){ u64 v=R; for(int i=0;i<q;i++) v=Tstep(v); return v&1; }
static double gamma; static int fl[20000];
#define EHI 120
#define BPMAX 15
static double dp[EHI+1][1<<BPMAX], ndp[EHI+1][1<<BPMAX];
static double g[20000][EHI+1];
static double agg[1<<BPMAX];
int main(int argc,char**argv){
    int B=atoi(argv[1]), Bp=atoi(argv[2]), m=atoi(argv[3]);
    int maxrb=argc>4?atoi(argv[4]):500;
    gamma=log(2.0)/log(3.0);
    for(int t=0;t<20000;t++) fl[t]=(int)floor(gamma*t+1e-9);
    int vmod=1<<Bp;
    for(int H=1;H<=EHI;H++) g[m][H]=1.0;
    for(int q=m-1;q>=B+Bp;q--){int de=fl[q+1]-fl[q];for(int H=1;H<=EHI;H++){double tot=0;for(int b=0;b<=1;b++){int H2=H+b-de;if(H2>=1&&H2<=EHI)tot+=g[q+1][H2];}g[q][H]=tot;}}
    memset(agg,0,sizeof agg); double tot_all=0; int nrb=0;
    for(u64 x=1;x<(1ULL<<B)&&nrb<maxrb;x+=2){
        u64 v=x;int o=0,al=1;
        for(int i=0;i<B;i++){o+=v&1; if(o<fl[i+1]+1){al=0;break;} v=Tstep(v);}
        if(!al)continue; nrb++;
        v=x;o=0;for(int i=0;i<B;i++){o+=v&1;v=Tstep(v);} int HB=o-fl[B];
        memset(dp,0,sizeof dp); dp[HB][0]=1.0;
        for(int u=0;u<Bp;u++){
            int q=B+u; int de=fl[q+1]-fl[q];
            memset(ndp,0,sizeof ndp);
            static int vp[1<<BPMAX];
            for(int W=0;W<vmod;W++){
                int sh=q+1-B; if(sh>Bp)sh=Bp; if(sh<0)sh=0;
                u64 Wpart=W&((1ULL<<sh)-1);
                u64 Rq=(x+(Wpart<<B))&((1ULL<<(q+1))-1);
                vp[W]=vpar(Rq,q);
            }
            for(int H=1;H<=EHI;H++)for(int W=0;W<vmod;W++){
                double val=dp[H][W]; if(val==0)continue; int vq=vp[W];
                for(int b=0;b<=1;b++){int H2=H+b-de; if(H2<1||H2>EHI)continue; int W2=(W+(((b+vq)&1)<<u))&(vmod-1); ndp[H2][W2]+=val;}
            }
            memcpy(dp,ndp,sizeof dp);
        }
        for(int H=1;H<=EHI;H++)for(int W=0;W<vmod;W++){double val=dp[H][W]; if(val==0)continue; double w=val*g[B+Bp][H]; agg[W]+=w; tot_all+=w;}
    }
    // normalize law p(W)=agg/tot_all ; Fourier T(u)=sum_W p(W) e^{2pi i u W/vmod}
    printf("nRB=%d B=%d Bp=%d m=%d tot=%.4e\n",nrb,B,Bp,m,tot_all);
    double uni=1.0/vmod;
    // DFT via direct sum for selected u (vmod up to 8192 -> full DFT O(vmod^2)=67M ok)
    int nth=64;
    // find top |T(u)| over all u by full DFT (real/imag)
    static double re[1<<BPMAX], im[1<<BPMAX];
    // use naive DFT but only need magnitudes; do it with recurrence per u? O(vmod^2)=67M*~10flops fine
    double maxT=0; int maxu=-1; double sumT2=0;
    for(int u=0;u<vmod;u++){
        double rr=0,ii=0;
        for(int W=0;W<vmod;W++){
            double p=agg[W]/tot_all;
            double ang=2*M_PI*u*W/vmod;
            rr+=p*cos(ang); ii+=p*sin(ang);
        }
        double T=sqrt(rr*rr+ii*ii); re[u]=rr; im[u]=ii;
        if(T>maxT){maxT=T;maxu=u;} sumT2+=T*T;
    }
    // Parseval check: sum_u |T(u)|^2 should = vmod * sum_W p(W)^2
    double ps=0; for(int W=0;W<vmod;W++){double p=agg[W]/tot_all; ps+=p*p;}
    printf("Parseval: sum|T|^2=%.6e  vmod*sum p^2=%.6e\n",sumT2,vmod*ps);
    printf("max |T(u)|=%.6f at u=%d (uniform would give |T|=0 for u!=0; random-fluct ~1/sqrt(vmod*eff))\n",maxT,maxu);
    // list top 10 modes
    for(int k=0;k<10;k++){double bt=-1;int bu=-1;for(int u=1;u<vmod;u++){double T=sqrt(re[u]*re[u]+im[u]*im[u]);if(T>bt){bt=T;bu=u;}}if(bu<0)break;printf("  u=%d |T|=%.5f\n",bu,bt);re[bu]=im[bu]=0;}
    // T(0)=1; also report |T| at low u and at u=vmod/2 etc
    printf("|T(1)|=%.5f |T(2)|=%.5f |T(vmod/2)|=%.5f\n",sqrt(re[1]*re[1]+im[1]*im[1]),sqrt(re[2]*re[2]+im[2]*im[2]),sqrt(re[vmod/2]*re[vmod/2]+im[vmod/2]*im[vmod/2]));
    return 0;
}
