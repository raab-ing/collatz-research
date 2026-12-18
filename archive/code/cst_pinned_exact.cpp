#include <cstdio>
#include <vector>
#include <cmath>
using namespace std;
int main(int argc,char**argv){
    int n=argc>1?atoi(argv[1]):481;
    int d=argc>2?atoi(argv[2]):304;
    int WMAX=d+2;
    vector<int> mw(n+2,0);
    for(int p=1;p<=n+1;p++){
        mw[p]=(int)ceil(p*log(2.0)/log(3.0));
        // adjust exactness
        while(powl(3.0L,mw[p])<powl(2.0L,p))mw[p]++;
        while(mw[p]>0&&powl(3.0L,mw[p]-1)>=powl(2.0L,p))mw[p]--;
    }
    vector<vector<double>> F(n+1,vector<double>(WMAX,0.0)),B(n+1,vector<double>(WMAX,0.0));
    F[0][0]=1.0;
    for(int p=1;p<=n;p++){
        int m=mw[p];
        double mx=0.0;
        for(int w=m;w<WMAX;w++){
            double v=F[p-1][w];
            if(w>=1)v+=F[p-1][w-1];
            F[p][w]=v;
            if(v>mx)mx=v;
        }
        if(mx>1e250){for(int w=0;w<WMAX;w++)F[p][w]*=1e-200;}
    }
    B[n][d]=1.0;
    for(int p=n-1;p>=0;p--){
        int m=mw[p+1];
        double mx=0.0;
        for(int w=0;w<WMAX;w++){
            double v=0.0;
            if(w>=m)v+=B[p+1][w];
            if(w+1>=m&&w+1<WMAX)v+=B[p+1][w+1];
            B[p][w]=v;
            if(v>mx)mx=v;
        }
        if(mx>1e250){for(int w=0;w<WMAX;w++)B[p][w]*=1e-200;}
    }
    vector<long double> prof(n+1,0.0L);
    long double hbin[6]={0,0,0,0,0,0};
    for(int p=1;p<=n;p++){
        long double num=0.0L,den=0.0L;
        long double jmax=0.0L;
        for(int w=0;w<WMAX-1;w++){
            long double j=(long double)F[p-1][w]*(long double)B[p][w+1];
            if(j>jmax)jmax=j;
        }
        for(int w=0;w<WMAX-1;w++){
            if(F[p-1][w]==0.0||B[p][w+1]==0.0)continue;
            long double j=(long double)F[p-1][w]*(long double)B[p][w+1];
            if(jmax>0&&j<jmax*1e-25L)continue;  // negligible states masked — kills overflow
            long double inc=powl(2.0L,p-1)/powl(3.0L,w);
            num+=j*inc;
            // height BEFORE the step at (p-1,w): alpha*w - (p-1)
            double alpha=log2(3.0);
            long double h=(long double)alpha*w-(p-1);
            int bin=(int)floor(h);
            if(bin<0)bin=0;
            if(bin>5)bin=5;
            hbin[bin]+=j*inc;
        }
        // per-position total path weight: sum_w F_{p-1}(w) B_{p-1}(w)
        for(int w=0;w<WMAX;w++){
            den+=(long double)F[p-1][w]*(long double)B[p-1][w];
        }
        if(den>0)prof[p]=num/den;
    }
    long double tot=0,first=0,last=0;
    for(int p=1;p<=n;p++)tot+=prof[p];
    for(int p=1;p<=20&&p<=n;p++)first+=prof[p];
    for(int p=n-19;p<=n;p++)last+=prof[p];
    printf("n=%d d=%d total accrual %.5Lf\n",n,d,tot);
    printf("first20 %.3Lf mid %.3Lf last20 %.3Lf midfrac %.1Lf%%\n",first,tot-first-last,last,100.0L*(tot-first-last)/tot);
    printf("pos5 %.5Lf pos10%% %.5Lf pos25%% %.5Lf center %.5Lf\n",
        prof[5],prof[(int)(n*0.1)],prof[(int)(n*0.25)],prof[n/2]);
    {
    long double htot=0;for(int b=0;b<6;b++)htot+=hbin[b];
    printf("accrual by height bin: ");
    for(int b=0;b<6;b++)printf("h%d=%.3Lf %.1Lf%%  ",b,hbin[b],100.0L*hbin[b]/(htot+1e-30L));
    printf("%c",10);
    }
    // population mass at lowest lattice points per probe position
    {
    int probes[6]={5,10,20,30,50,100};
    for(int pi=0;pi<6;pi++){
        int p=probes[pi]; if(p>=n)continue;
        double alpha=log2(3.0);
        long double tot=0;
        for(int w=0;w<WMAX-1;w++){
            if(F[p-1][w]==0.0||B[p][w+1]==0.0)continue;
            tot+=(long double)F[p-1][w]*(long double)B[p][w+1];
        }
        printf("pos%d lattice masses (w,h,share): ",p);
        int shown=0;
        for(int w=0;w<WMAX-1&&shown<6;w++){
            if(F[p-1][w]==0.0||B[p][w+1]==0.0)continue;
            long double j=(long double)F[p-1][w]*(long double)B[p][w+1];
            long double h=(long double)alpha*w-(p-1);
            printf("(%d,%.2Lf,%.1Lf%%) ",w,h,100.0L*j/(tot+1e-30L));
            shown++;
        }
        printf("%c",10);
    }
    }
    char fn[256];
    sprintf(fn,"data/cst-pinned-exact-%d.csv",n);
    FILE*f=fopen(fn,"w");
    for(int p=1;p<=n;p++)fprintf(f,"%d,%.8Lf\n",p,prof[p]);
    fclose(f);
    printf("saved %s\n",fn);
    return 0;
}
