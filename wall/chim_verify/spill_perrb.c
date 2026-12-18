#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef unsigned long long u64;
static u64 Tstep(u64 v){ return (v&1)?(3*v+1)/2:v/2; }
static int vpar(u64 R,int q){ u64 v=R; for(int i=0;i<q;i++) v=Tstep(v); return v&1; }
static double gamma; static int fl[8192];
#define EHI 80
static double dp[EHI+1][1<<14], ndp[EHI+1][1<<14];
static double g[8192][EHI+1];
static double spillw[1<<14];
int main(int argc,char**argv){
    int B=argc>1?atoi(argv[1]):16;
    int m=argc>2?atoi(argv[2]):40;
    int Bp=argc>3?atoi(argv[3]):12;
    int nRB=argc>4?atoi(argv[4]):20;
    int xstart=argc>5?atoi(argv[5]):1;
    gamma=log(2.0)/log(3.0);
    for(int t=0;t<8192;t++) fl[t]=(int)floor(gamma*t+1e-9);
    int s=m-B, vmod=1<<Bp;
    for(int H=1;H<=EHI;H++) g[m][H]=1.0;
    for(int q=m-1;q>=B+Bp;q--){int de=fl[q+1]-fl[q];for(int H=1;H<=EHI;H++){double tot=0;for(int b=0;b<=1;b++){int H2=H+b-de;if(H2>=1&&H2<=EHI)tot+=g[q+1][H2];}g[q][H]=tot;}}
    u64 lim=1ULL<<B; int tested=0;
    for(u64 x=xstart;x<lim && tested<nRB;x+=2){
        u64 v=x;int o=0,alive=1;
        for(int i=0;i<B;i++){int bit=v&1;o+=bit; if(o<fl[i+1]+1){alive=0;break;} v=Tstep(v);}
        if(!alive)continue;
        v=x;o=0;for(int i=0;i<B;i++){o+=v&1;v=Tstep(v);} int HB=o-fl[B];
        if(HB<1)continue; tested++;
        memset(dp,0,sizeof dp); dp[HB][0]=1.0;
        for(int u=0;u<Bp;u++){
            int q=B+u; int de=fl[q+1]-fl[q];
            memset(ndp,0,sizeof ndp);
            static int vp[1<<14];
            for(int W=0;W<vmod;W++){
                int sh=q+1-B; if(sh>Bp)sh=Bp; if(sh<0)sh=0;
                u64 Wpart = W & ((1ULL<<sh)-1);
                u64 Rq = (x + (Wpart<<B)) & ((1ULL<<(q+1))-1);
                vp[W]=vpar(Rq,q);
            }
            for(int H=1;H<=EHI;H++)for(int W=0;W<vmod;W++){
                double val=dp[H][W]; if(val==0)continue; int vq=vp[W];
                for(int b=0;b<=1;b++){int H2=H+b-de; if(H2<1||H2>EHI)continue; int W2=(W+(((b+vq)&1)<<u))&(vmod-1); ndp[H2][W2]+=val;}
            }
            memcpy(dp,ndp,sizeof dp);
        }
        memset(spillw,0,sizeof spillw); double tot=0;
        for(int H=1;H<=EHI;H++)for(int W=0;W<vmod;W++){double val=dp[H][W]; if(val==0)continue; double w=val*g[B+Bp][H]; spillw[W]+=w; tot+=w;}
        if(tot==0){printf("RB=%llu HB=%d: DEAD\n",(unsigned long long)x,HB);continue;}
        double uni=tot/vmod, chi2=0; int occ=0;
        for(int W=0;W<vmod;W++){if(spillw[W]>0)occ++; double d=spillw[W]-uni; chi2+=d*d/uni;}
        double p0=spillw[0]/tot;
        // also min/max ratio
        double mx=0,mn=1e300; for(int W=0;W<vmod;W++){if(spillw[W]>mx)mx=spillw[W]/tot; if(spillw[W]>0&&spillw[W]/tot<mn)mn=spillw[W]/tot;}
        printf("RB=%4llu HB=%2d tot=%9.3e chi2/df=%8.2f P0=%.3e(x%.3f) occ=%d/%d max=%.2fx min=%.2fx\n",
               (unsigned long long)x,HB,tot,chi2/(vmod-1),p0,p0*vmod,occ,vmod,mx*vmod,mn*vmod);
    }
    return 0;
}
