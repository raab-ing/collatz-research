// THE key experiment: autocorrelation of accelerated parity bits in REAL orbits,
// as a function of depth into the orbit. iid null = 0 everywhere.
// early bits are uniform across seeds (x mod 2^k) — structure must emerge with depth.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <omp.h>
#define MAXT 130
int main(){
    // depth bands: positions [1,20], [21,50], [51,100]
    // count pairs (bit at position p, bit at p+k) both odd/even across ensemble
    static double cnt[3][17][2][2], pairs[3][17]; // [band][lag][b1][b2]
    static long long nbands[3];
    static double densum[3], densq[3];
    long long N=4000000;
    long long lo=(1LL<<29)+1;
    #pragma omp parallel for schedule(dynamic,8192)
    for(long long i=0;i<N;i++){
        long long seed=lo+2*i*107+(long long)(i/1000)*2; // spread but deterministic-ish
        unsigned long long x=seed;
        unsigned char bits[MAXT]; int len=0;
        while(x!=1 && len<MAXT){
            int b=x&1;
            bits[len++]=b;
            x=b?(3*x+1)/2:x/2;
        }
        // thread-local accumulation then merge
        double lc[3][17][2][2]={{{{0}}}}; double lp[3][17]={{0}};
        long long ln[3]={0}; double ld[3]={0},ld2[3]={0};
        for(int band=0;band<3;band++){
            int a=band==0?1:band==1?21:51, z=band==0?20:band==1?50:100;
            int cntpos=0;
            for(int p=a;p<=z && p<len;p++){
                cntpos++;
                ld[band]+=bits[p-1];
                for(int k=1;k<=16;k++){
                    if(p+k-1<len && p+k<=z+16){
                        lc[band][k][bits[p-1]][bits[p+k-1]]++;
                        lp[band][k]++;
                    }
                }
            }
            if(cntpos){ln[band]+=cntpos;}
        }
        #pragma omp critical
        {
            for(int band=0;band<3;band++){
                nbands[band]+=ln[band];
                densum[band]+=ld[band];
                for(int k=1;k<=16;k++)for(int u=0;u<2;u++)for(int v=0;v<2;v++){
                    cnt[band][k][u][v]+=lc[band][k][u][v];
                    if(u==0&&v==0)pairs[band][k]+=lp[band][k];
                }
            }
        }
    }
    printf("mean bit densities by depth band: ");
    for(int band=0;band<3;band++)printf("%.4f ",densum[band]/nbands[band]);
    printf("\n\nlag  |  shallow[1-20]  mid[21-50]  deep[51-100]   (C(k) = cov of bits, iid=0)\n");
    for(int k=1;k<=16;k++){
        printf("%3d  ",k);
        for(int band=0;band<3;band++){
            double n=0; double m00=cnt[band][k][0][0],m01=cnt[band][k][0][1],m10=cnt[band][k][1][0],m11=cnt[band][k][1][1];
            n=m00+m01+m10+m11;
            if(n<1000){printf("     ---       ");continue;}
            double p1=(m10+m11)/n, p2=(m01+m11)/n, joint=m11/n;
            double cov=joint-p1*p2;
            printf("   %+.5f      ",cov);
        }
        printf("\n");
    }
    return 0;
}
