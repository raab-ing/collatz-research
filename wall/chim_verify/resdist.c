// Exact residue distribution mod 2^j for PSC-m words:
// #{w: r_w == c mod 2^j} = sum_{u in {0,1}^j prefix-PSC, rho_j(u)=c} Ext(E_j(u), m-j)
// where Ext(E at time j, s=m-j steps) from ways-table continuation.
// rho_{t+1} = rho_t + (b + v_t)*2^t mod 2^{t+1}; v_t = T^t(rho_t-prefix) mod 2.
// We compute rho via direct orbit of prefix residue.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long double ld;
static ld ways[505][128];
int M,EMAX;
double gamma_;
int e_[505];
// Ext(j,E,s): #continuations of length s from (time j, height E>=1)
// = sum over paths: computed backward: F[j][E][s]
// ways[t][E] is forward count; Ext needs backward DP per (j,s).
// F_s(E at time j) = #strings length s keeping E>=1 ending anytime.
// Compute G[j][E] = #valid continuations of length s starting at time j height E.
// G[j][E] = sum_b G[j+1][E+b-e_j] (if E+b-e_j>=1), base G[j+s][*]=1 for E>=1.
ld ***G; // G[s][j][E] too big; instead compute per needed (j,s) on demand
// Simpler: for fixed j and s, do backward DP over times j..j+s.
// heights E bounded by EMAX.
ld ext_count(int j,int E,int s){
    // dp[E] current counts at time j+s going backward to j
    static ld cur[128],nxt[128];
    for(int i=0;i<EMAX;i++){cur[i]=0;nxt[i]=0;}
    // at time j+s: any E>=1 counts 1
    for(int i=1;i<EMAX;i++)cur[i]=1.0L;
    // step back t=j+s-1 .. j
    for(int t=j+s-1;t>=j;t--){
        for(int i=0;i<EMAX;i++)nxt[i]=0;
        for(int E=1;E<EMAX;E++){
            // forward transition E->E+b-e_t ; inverse: predecessors E' with E'+b-e_t=E
            // E' = E - b + e_t, b in{0,1}, E'>=1 -> but we go backward: from E at t+1,
            // predecessors at t are E_b = E - b + e_t for b=0,1 with E_b>=1? 
            // forward: E2 = E1 + b - e_t => E1 = E2 - b + e_t
            for(int b=0;b<=1;b++){
                int E1=E - b + e_[t];
                if(E1>=1 && E1<EMAX) nxt[E1]+=cur[E];
            }
        }
        memcpy(cur,nxt,sizeof cur);
    }
    return cur[E];
}
int main(int argc,char**argv){
    M=argc>1?atoi(argv[1]):30;   // word length m
    int j=argc>2?atoi(argv[2]):j?0:0; j=argc>2?atoi(argv[2]):20; // prefix length
    EMAX=argc>3?atoi(argv[3]):60;
    gamma_=log(2.0)/log(3.0);
    for(int t=0;t<=M+2;t++) e_[t]=(int)floor(gamma_*(t+1))-(int)floor(gamma_*t);
    FILE*f=fopen("ways.bin","rb");
    if(f){fread(ways,sizeof(ld),(size_t)505*128,f);fclose(f);}
    // enumerate j-prefixes via DFS tracking E_t, rho_t, o_t, and orbit value for v_t
    // rho_t = r_{prefix} mod 2^t ; v_t = T^t(rho_t) mod 2 -- but we need rho_{t+1}:
    // rho_{t+1}=rho_t+(b+v_t)2^t ; v_t = parity of T^t(x_t), x_t=rho_t (t-bit residue)
    // compute T^t(x_t) mod 2 by iterating orbit of x_t for t steps -- O(t) per node.
    // For speed, track orbit value y_t = T^t(x_prefix) incrementally? y depends on full x.
    // x_prefix = rho_t < 2^t ; T^t(x) mod 2 = ? compute on demand O(t).
    int s=M-j;
    // distribution hist[c] for c in [0,2^j)
    int JMAX = j<=22?(1<<j):0;
    if(JMAX==0){fprintf(stderr,"j too big\n");return 1;}
    ld *hist=calloc(JMAX,sizeof(ld));
    ld total=0;
    // DFS
    // state per depth t: E_t (int), rho (mod 2^t), xval? we need v_t=T^t(rho_t) mod2
    // iterate orbit of rho_t t steps each node: cost O(t). nodes~2^j * avg j/2 ~ j*2^{j-1}
    // for j=20: ~10M orbit-steps*... acceptable.
    // iterative DFS with explicit stack
    typedef struct{int E; long rho; int o; long xv;} St;
    // xv = T^t(rho_t) full value? we need mod 2 only but orbit needs actual value mod higher?
    // T^t(x) mod 2 for x=rho_t<2^t: T^t(x)=(3^{o_t}x+Q_t)/2^t -- compute via orbit mod 2^{?}
    // orbit parity at step t needs x mod 2^{t+1}: x=rho_t<2^t so x mod 2^{t+1}=x -- orbit of x
    // gives T^t(x) exactly as integer (huge) -- mod 2 only needs parities -- but T^t(x) mod 2
    // = parity of the (t+1)-th iterate = determined by x mod 2^{t+1}=x -- iterate x's orbit t steps O(t)
    // values grow ~ (3/2)^t * x ~ 2^{0.4t}*2^t -- fits u64 for t<=40? x<2^t,T^t~2^{1.4t}--t=40:2^56 ok; t=60 overflow
    // use __int128 or mod 2^{t+2}: T^t(x) mod 2 needs exact parity -- T^t(x)=(3^{o_t}x+Q_t)/2^t
    // parity = ((3^{o_t}x+Q_t)>>t)&1 -- compute numerator mod 2^{t+1}: need x mod 2^{t+1},o_t,Q_t mod 2^{t+1}
    // Q_t mod 2^{t+1} trackable: Q_{t+1} from Q_t? T^{t+1}(x)=(3T^t(x)+1)/2 or T^t(x)/2
    // Instead: track y_t = T^t(x_prefix_so_far)? NO - rho changes each append.
    // SIMPLEST correct: at each node, rho_t known (<2^t). v_t = orbit-parity at step t of seed rho_t.
    // Compute by iterating T on rho_t for t steps, taking parity at step t -- but we need parity of T^t(rho_t)
    // which is bit t of ITS orbit -- iterate t steps O(t).
    // For j<=20 total cost ~ sum_t 2^t * t ~ 20*2^20 ~ 20M*Tstep -- fine.
    // DFS stack
    int top=0;
    static int stE[64]; static long stRho[64]; static int stO[64]; static char stB[64];
    stE[0]=0; stRho[0]=0; stO[0]=0; top=1; stB[0]=-1;
    long long nodes=0, valid=0;
    while(top>0){
        int t=top-1;
        int b = stB[t]+1;
        if(b>1){top--;continue;}
        stB[t]=b;
        // append bit b at position t -> new length t+1
        int E = stE[t];
        int E2 = E + b - e_[t];
        if(E2<1) continue; // killed
        // compute rho_{t+1}: need v_t = parity of T^t(seed=rho_t) -- rho_t=stRho[t], length t
        // v_t computed only when t>=1? for t=0 rho_0=0,T^0=0,v=0
        long rho_t = stRho[t];
        int vt=0;
        if(t>0){
            // iterate orbit of rho_t for t steps, get T^t(rho_t) mod 2
            unsigned long long vv=rho_t;
            for(int i=0;i<t;i++){ vv = (vv&1)? (3*vv+1)/2 : vv/2; }
            vt = vv&1;
        }
        long rho2 = rho_t + (long)((b+vt)&1) * (1L<<t);
        rho2 &= (t+1<63)? ((1L<<(t+1))-1) : -1;
        nodes++;
        if(t+1==j){
            // leaf: record E2,rho2,o2
            int o2=stO[t]+b;
            // Ext(E2 at time j, s steps)
            ld ex=ext_count(j,E2,s);
            if(ex>0){ hist[rho2]+=ex; total+=ex; valid+=ex; }
            continue;
        }
        // push
        stE[t+1]=E2; stRho[t+1]=rho2; stO[t+1]=stO[t]+b; stB[t+1]=-1; top++;
    }
    fprintf(stderr,"j=%d m=%d nodes=%lld valid_ext=%.3Le\n",j,M,nodes,(double)total);
    // output distribution stats
    int J=JMAX;
    ld mx=0; int cmax=0; double chi=0,mean=0;
    for(int c=0;c<J;c++){ld v=hist[c]; if(v>mx){mx=v;cmax=c;} mean+=(double)v;}
    mean/=(double)total;
    for(int c=0;c<J;c++){double d=((double)hist[c]/(double)total - mean); chi+=d*d/mean;}
    printf("m=%d j=%d N(m)~%.3Le  mean_per_class=%.4g  max=%.4g at c=%d  chi2/df=%.3f\n",
        M,j,(double)total,mean,(double)mx,cmax,chi/(J-1));
    // print smallest residues' counts
    printf("small-c counts (c<32):\n");
    for(int c=0;c<32&&c<J;c++) printf("  c=%d cnt=%.6g\n",c,(double)hist[c]);
    return 0;
}
