// DP over (t, E, mx) : count surviving paths by max height mx (capped).
// Transition t->t+1: E2 = E + b - e[t], b in {0,1}, require E2>=1.
// mx2 = max(mx, E2). Start: ways[0][0][0]=1 (E=0,mx=0), E2>=1 forced first step.
// Output: for each mx threshold h, count = sum_{mx>=h, E} ways[B][E][mx]
// and tail ratio vs N(B).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef long double ld;
int main(int argc,char**argv){
    int B=argc>1?atoi(argv[1]):300;
    int EMAX=argc>2?atoi(argv[2]):200;   // height cap
    double gamma=log(2.0)/log(3.0);
    int *e=malloc((B+2)*sizeof(int));
    for(int t=0;t<=B;t++) e[t]=(int)floor(gamma*(t+1))-(int)floor(gamma*t);
    // ways[t][E][mx] -> use 2 layers; E,mx in [0,EMAX)
    ld *cur=calloc((size_t)EMAX*EMAX,sizeof(ld));
    ld *nxt=calloc((size_t)EMAX*EMAX,sizeof(ld));
    cur[0*EMAX+0]=1.0L;
    for(int t=0;t<B;t++){
        memset(nxt,0,(size_t)EMAX*EMAX*sizeof(ld));
        for(int E=0;E<EMAX;E++)for(int mx=0;mx<EMAX;mx++){
            ld w=cur[E*EMAX+mx]; if(w==0)continue;
            for(int b=0;b<=1;b++){
                int E2=E+b-e[t];
                if(E2<1||E2>=EMAX)continue;
                int mx2=E2>mx?E2:mx; if(mx2>=EMAX)mx2=EMAX-1;
                nxt[E2*EMAX+mx2]+=w;
            }
        }
        ld*tmp=cur;cur=nxt;nxt=tmp;
    }
    // survivors at time B: sum over E>=1, all mx
    ld N=0; for(int E=1;E<EMAX;E++)for(int mx=0;mx<EMAX;mx++)N+=cur[E*EMAX+mx];
    printf("B=%d N=%.3Le log2N=%.2f\n",B,N,log2((double)N));
    // tail: count with mx>=h
    printf(" h      count>=h      P(max>=h)      -ln P *B/h^2 (kappa est)\n");
    for(int h=4;h<EMAX;h+=2){
        ld c=0; for(int E=1;E<EMAX;E++)for(int mx=h;mx<EMAX;mx++)c+=cur[E*EMAX+mx];
        if(c<=0)continue;
        double p=(double)(c/N);
        double kappa=-log(p)*B/((double)h*h);
        printf("%3d  %.6Le  %.3e   %.3f\n",h,c,p,kappa);
    }
    return 0;
}
