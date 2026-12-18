/* hrxl.c — per-level strip re-entry probability rho_L and entry counts:
   does rho_L stay bounded below 1 uniformly in L (scale-invariance)
   or deteriorate? Critical input for the ladder union bound. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

static uint64_t rngs = 0x13572468abcdf0ull;
static inline uint64_t xr(void){ rngs^=rngs<<13; rngs^=rngs>>7; rngs^=rngs<<17; return rngs; }
static inline double unif(void){ return (xr()>>11) * (1.0/9007199254740992.0); }

#define XMAX 400.0
static double h = 0.005;
static int N;
static double *V;
static double gam = 0.6309297535714574;
static double u, d, p;

static inline double Vat(double x){
    if(x <= 0.0) return 0.0;
    if(x >= XMAX) return x;
    double fi = x/h - 0.5;
    int i = (int)fi;
    double fr = fi - i;
    if(i < 0) return V[0];
    if(i >= N-1) return V[N-1];
    return V[i]*(1.0-fr) + V[i+1]*fr;
}

#define NL 8
int main(void){
    u = 1.0-gam; d = gam; p = gam;
    N = (int)(XMAX/h);
    V = malloc(sizeof(double)*N);
    FILE *f = fopen("vchk.bin","rb");
    if(!f || fread(V,sizeof(double),N,f)!=(size_t)N){ fprintf(stderr,"need vchk.bin\n"); return 1; }
    fclose(f);

    double lv[NL]; for(int i=0;i<NL;i++) lv[i]=2.0+i;   /* L = 2..9 */
    int T=6000; long long trials=15000;
    /* state machine per level: 0 = above strip, 1 = inside.
       On exit (inside -> above): count exits; if later re-enters, count return.
       rho_L = (exits followed by any re-entry) / total exits.
       Simpler exact bookkeeping: count entries E and whether count geometric:
       use ratio P(E>=j+1)/P(E>=j) at small j instead — cleaner. */
    static long long entries[NL][64]={0};   /* entry-count histogram per path */
    static long long npaths[NL]={0};
    for(long long tr=0;tr<trials;tr++){
        double Y=0.5;
        int cnt[NL]={0}; int in[NL];
        for(int i=0;i<NL;i++){ in[i]=(0.5<=lv[i]); cnt[i]=0; }
        int started[NL]={0};
        for(int t=1;t<=T;t++){
            double vu = Vat(Y+u), vd = Vat(Y-d);
            double pu = p*vu, pd = (1.0-p)*vd;
            if(pu+pd<=0) break;
            int b = unif()*(pu+pd) < pu ? 1 : 0;
            Y += b ? u : -d;
            if(Y<=0) break;
            for(int i=0;i<NL;i++){
                int now = (Y<=lv[i]);
                if(now && !in[i] && started[i]) cnt[i]++;   /* re-entry after first exit */
                if(!now) started[i]=1;
                in[i]=now;
            }
        }
        for(int i=0;i<NL;i++){
            npaths[i]++;
            if(cnt[i]<63) entries[i][cnt[i]]++; else entries[i][63]++;
        }
    }
    printf("per-level re-entry count distribution (post-first-exit re-entries):\n");
    printf("  level   P(E=0)   P(E>=1)  ratio j1  ratio j2  ratio j3  mean entries\n");
    for(int i=0;i<NL;i++){
        double tot=npaths[i];
        double pe0=entries[i][0]/tot;
        long long ge[4]={0};
        for(int j=1;j<64;j++){ if(j>=1)ge[1]+=entries[i][j]; if(j>=2)ge[2]+=entries[i][j]; if(j>=3)ge[3]+=entries[i][j]; }
        double mean=0; for(int j=0;j<64;j++) mean+=j*entries[i][j];
        mean/=tot;
        double r1 = ge[1]? (double)ge[2]/ge[1] : 0;
        double r2 = ge[2]? (double)ge[3]/ge[2] : 0;
        printf("  L=%.0f   %.4f   %.4f    %.3f    %.3f     mean %.3f   P(E>=1)=%.4f\n",
            lv[i], pe0, ge[1]/tot, r1, r2, mean, ge[1]/tot);
    }
    return 0;
}
