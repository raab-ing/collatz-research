#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef unsigned long long u64;
static u64 Tstep(u64 v){ return (v&1)?(3*v+1)/2:v/2; }
static int vpar(u64 R,int q){ u64 v=R; for(int i=0;i<q;i++) v=Tstep(v); return v&1; }
static double gamma; static int fl[20000];
#define EHI 120
static double dp[EHI+1][1<<13], ndp[EHI+1][1<<13]; // Bp<=13
static double g[20000][EHI+1];
int main(int argc,char**argv){
    int B=atoi(argv[1]), Bp=atoi(argv[2]);
    int mlo=atoi(argv[3]), mhi=atoi(argv[4]); // two m values to check convergence
    gamma=log(2.0)/log(3.0);
    for(int t=0;t<20000;t++) fl[t]=(int)floor(gamma*t+1e-9);
    int vmod=1<<Bp;
    // pick a few RB survivors at level B
    u64 RBs[8]; int nrb=0;
    for(u64 x=1;x<(1ULL<<B)&&nrb<8;x+=2){
        u64 v=x;int o=0,al=1;
        for(int i=0;i<B;i++){o+=v&1; if(o<fl[i+1]+1){al=0;break;} v=Tstep(v);}
        if(al){RBs[nrb++]=x;}
    }
    printf("RBs:"); for(int i=0;i<nrb;i++)printf(" %llu",(unsigned long long)RBs[i]); printf("\n");
    for(int mi=0;mi<2;mi++){
        int m=mi?mhi:mlo;
        // backward g for positions B+Bp..m-1
        for(int H=1;H<=EHI;H++) g[m][H]=1.0;
        for(int q=m-1;q>=B+Bp;q--){int de=fl[q+1]-fl[q];for(int H=1;H<=EHI;H++){double tot=0;for(int b=0;b<=1;b++){int H2=H+b-de;if(H2>=1&&H2<=EHI)tot+=g[q+1][H2];}g[q][H]=tot;}}
        for(int ri=0;ri<nrb;ri++){
            u64 x=RBs[ri];
            u64 v=x;int o=0;for(int i=0;i<B;i++){o+=v&1;v=Tstep(v);} int HB=o-fl[B];
            memset(dp,0,sizeof dp); dp[HB][0]=1.0;
            for(int u=0;u<Bp;u++){
                int q=B+u; int de=fl[q+1]-fl[q];
                memset(ndp,0,sizeof ndp);
                static int vp[1<<13];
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
            static double sw[1<<13]; memset(sw,0,sizeof sw); double tot=0;
            for(int H=1;H<=EHI;H++)for(int W=0;W<vmod;W++){double val=dp[H][W]; if(val==0)continue; double w=val*g[B+Bp][H]; sw[W]+=w; tot+=w;}
            double uni=tot/vmod,chi2=0;int occ=0;double p0=sw[0]/tot;
            for(int W=0;W<vmod;W++){if(sw[W]>0)occ++;double d=sw[W]-uni;chi2+=d*d/uni;}
            double mx=0;for(int W=0;W<vmod;W++)if(sw[W]/tot>mx)mx=sw[W]/tot;
            printf("m=%3d RB=%4llu HB=%d tot=%.3e chi2/df=%8.1f P0=%.3e(x%.3f) occ=%d/%d max=%.2fx\n",
                   m,(unsigned long long)x,HB,tot,chi2/(vmod-1),p0,p0*vmod,occ,vmod,mx*vmod);
        }
    }
    return 0;
}
