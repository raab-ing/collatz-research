// Find actual max height reached by ANY survivor at time B, and the count there.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef long double ld;
int main(int argc,char**argv){
    int B=argc>1?atoi(argv[1]):300;
    int EMAX=argc>2?atoi(argv[2]):400;
    double gamma=log(2.0)/log(3.0);
    int *e=malloc((B+2)*sizeof(int));
    for(int t=0;t<=B;t++) e[t]=(int)floor(gamma*(t+1))-(int)floor(gamma*t);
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
    // find max mx with any count
    int maxmx=-1; ld cnt_at_max=0, N=0;
    for(int E=1;E<EMAX;E++)for(int mx=0;mx<EMAX;mx++){ld w=cur[E*EMAX+mx];N+=w;if(w>0&&mx>maxmx){maxmx=mx;cnt_at_max=w;}}
    // recompute count at exactly maxmx
    ld c=0;for(int E=1;E<EMAX;E++)c+=cur[E*EMAX+maxmx];
    printf("B=%d  maxmx=%d  count_at_max=%.3Le  N=%.3Le\n",B,maxmx,c,N);
    printf("maxmx/sqrt(B)=%.3f  maxmx/B=%.4f\n",maxmx/sqrt(B),(double)maxmx/B);
    // also: distribution of mx near top
    for(int h=maxmx;h>maxmx-8&&h>0;h--){
        ld cc=0;for(int E=1;E<EMAX;E++)for(int mx=h;mx<EMAX;mx++)cc+=cur[E*EMAX+mx];
        printf("  mx>=%d count=%.3Le\n",h,cc);
    }
    return 0;
}
