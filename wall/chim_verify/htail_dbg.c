#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef long double ld;
int main(int argc,char**argv){
    int B=argc>1?atoi(argv[1]):60;
    int EMAX=argc>2?atoi(argv[2]):128;
    double gamma=log(2.0)/log(3.0);
    int *e=malloc((B+2)*sizeof(int));
    for(int t=0;t<=B;t++) e[t]=(int)floor(gamma*(t+1))-(int)floor(gamma*t);
    static ld ways[505][128]; memset(ways,0,sizeof ways);
    ways[0][0]=1.0L;
    for(int t=0;t<B && t<500;t++){
        for(int E=0;E<EMAX && E<128;E++){
            ld w=ways[t][E]; if(w==0)continue;
            for(int b=0;b<=1;b++){
                int E2=E+b-e[t];
                if(E2>=1 && E2<EMAX && E2<128) ways[t+1][E2]+=w;
            }
        }
        if(t%10==9){ld N=0;for(int E=1;E<128;E++)N+=ways[t+1][E];
            double Nd=(double)N; double lg=Nd>0?log(Nd)/log(2.0):-999;
            printf("t=%d N=%.6g log2=%.2f\n",t+1,Nd,lg/(t+1));}
    }
    return 0;
}
