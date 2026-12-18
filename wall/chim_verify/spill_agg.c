#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef unsigned long long u64;
static u64 Tstep(u64 v){ return (v&1)?(3*v+1)/2:v/2; }
static int vpar(u64 R,int q){ u64 v=R; for(int i=0;i<q;i++) v=Tstep(v); return v&1; }
static double gamma; static int fl[20000];
#define EHI 120
#define BPMAX 13
static double dp[EHI+1][1<<BPMAX], ndp[EHI+1][1<<BPMAX];
static double g[20000][EHI+1];
static double agg[1<<BPMAX];
int main(int argc,char**argv){
    int B=atoi(argv[1]), Bp=atoi(argv[2]), m=atoi(argv[3]);
    int maxrb=argc>4?atoi(argv[4]):400;
    gamma=log(2.0)/log(3.0);
    for(int t=0;t<20000;t++) fl[t]=(int)floor(gamma*t+1e-9);
    int vmod=1<<Bp;
    for(int H=1;H<=EHI;H++) g[m][H]=1.0;
    for(int q=m-1;q>=B+Bp;q--){int de=fl[q+1]-fl[q];for(int H=1;H<=EHI;H++){double tot=0;for(int b=0;b<=1;b++){int H2=H+b-de;if(H2>=1&&H2<=EHI)tot+=g[q+1][H2];}g[q][H]=tot;}}
    memset(agg,0,sizeof agg); double tot_all=0; int nrb=0;
    // enumerate ALL B-survivors up to maxrb or exhaust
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
    double uni=tot_all/vmod;
    // chi2 with Kahan-ish: compute in long double for safety
    long double chi2=0; int occ=0; double mx=0,mn=1e300,p0=agg[0]/tot_all;
    for(int W=0;W<vmod;W++){if(agg[W]>0)occ++; long double d=(long double)agg[W]-uni; chi2+=(double)(d*d/uni); double r=agg[W]/tot_all; if(r>mx)mx=r; if(r>0&&r<mn)mn=r;}
    printf("B=%d Bp=%d m=%d nRB=%d tot=%.4e\n",B,Bp,m,nrb,tot_all);
    printf("AGG spill mod 2^%d: occ=%d/%d chi2/df=%.1f P0=%.4e(x%.4f) max=%.2fx min=%.3fx\n",
           Bp,occ,vmod,(double)(chi2/(vmod-1)),p0,p0*vmod,mx*vmod,mn*vmod);
    // print top deviations
    int idx[8]; for(int i=0;i<8;i++)idx[i]=-1;
    for(int W=0;W<vmod;W++){double r=agg[W]/tot_all*vmod; for(int i=0;i<8;i++){if(idx[i]<0||r>(agg[idx[i]]/tot_all*vmod)){for(int j=7;j>i;j--)idx[j]=idx[j-1];idx[i]=W;break;}}}
    printf("top ratios:"); for(int i=0;i<8;i++)printf(" W%d=%.2f",idx[i],agg[idx[i]]/tot_all*vmod); printf("\n");
    return 0;
}
