// regression structure: after a window of w=10 bits with odd-count c,
// what is the odd-count of the next 10 bits? by depth band. iid null: flat ~5.
#include <stdio.h>
#include <math.h>
#include <omp.h>
#define MAXT 130
int main(){
    static double nxt[3][11], nn[3][11]; // band, count c in window -> next-window odd count sum, n
    long long N=4000000;
    long long lo=(1LL<<29)+1;
    #pragma omp parallel for schedule(dynamic,8192)
    for(long long i=0;i<N;i++){
        long long seed=lo+2*i*107+(long long)(i/1000)*2;
        unsigned long long x=seed;
        unsigned char bits[MAXT]; int len=0;
        while(x!=1 && len<MAXT){
            int b=x&1; bits[len++]=b;
            x=b?(3*x+1)/2:x/2;
        }
        double ln[3][11]={{0}}, lnn[3][11]={{0}};
        for(int band=0;band<3;band++){
            int a=band==0?1:band==1?21:51;
            for(int start=a;start+19<a+40 && start+19<len;start++){
                int c=0; for(int j=0;j<10;j++)c+=bits[start-1+j];
                int c2=0; for(int j=10;j<20;j++)c2+=bits[start-1+j];
                ln[band][c]+=c2; lnn[band][c]++;
            }
        }
        #pragma omp critical
        for(int band=0;band<3;band++)for(int c=0;c<=10;c++){nxt[band][c]+=ln[band][c];nn[band][c]+=lnn[band][c];}
    }
    printf("odd-count in window -> mean odd-count in NEXT 10 bits (iid null = 5.0 flat)\n");
    printf(" c   shallow[1-20]   mid[21-50]   deep[51-100]\n");
    for(int c=0;c<=10;c++){
        printf("%3d  ",c);
        for(int band=0;band<3;band++){
            if(nn[band][c]>100)printf("  %.3f(n=%.1e) ",nxt[band][c]/nn[band][c],nn[band][c]);
            else printf("      ---       ");
        }
        printf("\n");
    }
    return 0;
}
