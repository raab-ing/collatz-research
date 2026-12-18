// full deviation structure at a floor time: all j, cumulative sum vs noise
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
static u128 T(u128 v){return (v&1)?(3*v+1)/2:v/2;}
static double gam=0.6309297535714574;
static double alp=1.584962500721156;
int main(int argc,char**argv){
    u64 m=strtoull(argv[1],0,10);
    u128 v=m; int W=0;
    int opos[2048]; double n=0.0;
    for(int t=1;t<600;t++){
        int p=(int)(v&1);
        if(p)opos[W+1]=t-1;
        W+=p; v=T(v);
        n = p ? (3*n+1)/2 : n/2;
        int fl=(int)(gam*t+1e-9);
        if(W-fl<1)break;
        int target = argc>2?atoi(argv[2]):162;
        if(t==target){
            printf("t=%d W=%d noise=%.4f\n",t,W,n);
            double sumdev=0; double maxterm=0; int maxj=0;
            // distribution of delta_j
            int neg=0,pos=0;
            for(int k=W;k>=1;k--){
                int j=W-k;
                int d=t-opos[k];
                double delta = d - alp*j;
                double term = pow(2,-delta);
                sumdev += term;
                if(term>maxterm){maxterm=term;maxj=j;}
                if(delta<0)neg++; else pos++;
                if(j%10==0)printf("  j=%3d d=%3d delta=%+8.2f term=%9.5f cumsum=%.4f\n",j,d,delta,term,sumdev);
            }
            printf("FINAL: sumdev=%.4f noise=%.4f ratio=%.4f maxterm=%.4f at j=%d neg/pos=%d/%d\n",
                sumdev,n,sumdev/n,maxterm,maxj,neg,pos);
        }
    }
    return 0;
}
