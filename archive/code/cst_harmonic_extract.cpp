#include <cstdio>
#include <vector>
#include <cstring>
#include <cmath>
using namespace std;
// Full-band Cesaro extraction of harmonic ratios.
// Runs survival recursion to depth TMAX, accumulating ratio sums over the
// late window [TMAX/2,TMAX] for every band state, then writes table:
// u d h rup rdn oscflag  — ratios averaged in depth (Cesaro).
int main(){
    double alpha=log2(3.0),beta=alpha-1.0,rho=1.0/alpha;
    double HB=13.0;
    const int TMAX=10000;
    const int W=16;
    static double cur[10012][18],nxt[10012][18];
    static double sumup[10012][18],sumdn[10012][18],sumsq[10012][18];
    static double cnt[10012][18];
    for(int t=0;t<TMAX+2;t++)for(int k=0;k<W;k++){
        cur[t][k]=1.0;sumup[t][k]=sumdn[t][k]=sumsq[t][k]=cnt[t][k]=0.0;
    }
    int AW=TMAX/2; // averaging window start
    for(int r=1;r<=TMAX;r++){
        int tlim=r<TMAX?r:TMAX;
        for(int t=0;t<=tlim;t++){
            int u0=(int)floor(t/alpha)-1;
            for(int k=0;k<W;k++){
                int u=u0+k,d=t-u;
                double h=u*beta-d;
                if(d<0||u<0||h<=1e-12||h>=HB){nxt[t][k]=0.0;continue;}
                int u0p=(int)floor((t+1)/alpha)-1;
                int ku=(u+1)-u0p;
                double up=0.0;
                if(ku>=0&&ku<W)up=cur[t+1][ku];
                int kd=u-u0p;
                double dn=0.0;
                if(kd>=0&&kd<W)dn=cur[t+1][kd];
                nxt[t][k]=rho*up+(1-rho)*dn;
            }
        }
        for(int t=0;t<=tlim;t++)memcpy(cur[t],nxt[t],sizeof(double)*W);
        // accumulate ratios in late window every 5 iterations
        if(r>=AW && r%5==0){
            for(int t=0;t<=tlim;t++){
                int u0=(int)floor(t/alpha)-1;
                for(int k=0;k<W;k++){
                    int u=u0+k,d=t-u;
                    double h=u*beta-d;
                    if(d<0||u<0||h<=1e-12||h>=HB-1.0)continue;
                    double v=cur[t][k];
                    if(v<=0)continue;
                    int u0p=(int)floor((t+1)/alpha)-1;
                    int ku=(u+1)-u0p,kd=u-u0p;
                    if(ku<0||ku>=W||kd<0||kd>=W)continue;
                    double vup=cur[t+1][ku],vdn=cur[t+1][kd];
                    if(vup<=0||vdn<=0)continue;
                    sumup[t][k]+=vup/v;sumdn[t][k]+=vdn/v;
                    sumsq[t][k]+=(vup/v)*(vup/v);
                    cnt[t][k]+=1.0;
                }
            }
        }
        if(r%2000==0)printf("depth %d done\n",r);
    }
    // write table
    FILE*f=fopen("data/cst-harmonic-cesaro-table.csv","w");
    fprintf(f,"u,d,h,rup,rdn,rupstd\n");
    int nout=0;
    for(int t=0;t<TMAX;t++){
        int u0=(int)floor(t/alpha)-1;
        for(int k=0;k<W;k++){
            if(cnt[t][k]<10)continue;
            int u=u0+k,d=t-u;
            double h=u*beta-d;
            double ru=sumup[t][k]/cnt[t][k];
            double rd=sumdn[t][k]/cnt[t][k];
            double sd=sqrt(fmax(0.0,sumsq[t][k]/cnt[t][k]-ru*ru));
            fprintf(f,"%d,%d,%.10f,%.8f,%.8f,%.8f\n",u,d,h,ru,rd,sd);
            nout++;
        }
    }
    fclose(f);
    printf("wrote %d states\n",nout);
    return 0;
}
