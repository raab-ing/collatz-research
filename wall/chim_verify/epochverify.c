// verify Lemmas 3.1-3.3 in exact enumeration: strip epochs in cone words.
// strip A=[1,L]. count epochs, measure epoch length tails and contribution tails
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double gam=0.6309297535714574;
static int N,L;
static long long ep_len_hist[40]={0}, ep_tot=0;
static long long kcount[12]={0}; // distribution of epoch count per word
static double contrib_sum=0; static long long contrib_cnt=0;
static long long contrib_tail[16]={0}; // contribution in units of 1/3-ish bins
// walk each confined word; decompose into strip epochs
static void analyze(int len,int*bits){
    int t=0;
    int epochs=0;
    while(t<len){
        // compute height at time t
        // scan ahead: are we in strip? reconstruct heights
        // simpler: single pass below — this function unused; see dfs version
        break;
    }
}
// simpler: recursive dfs tracking in/out of strip
static void dfs(int t,int W,int instrip,int eplen,double epcontrib,int epcnt){
    if(t==N){
        if(instrip){
            ep_len_hist[eplen<40?eplen:39]++;
            int cb=(int)(epcontrib*3); if(cb>15)cb=15; contrib_tail[cb]++;
        }
        if(epcnt<12)kcount[epcnt]++;
        return;
    }
    int fl=(int)(gam*t+1e-9);
    int X=W-fl;
    for(int b=0;b<=1;b++){
        int W2=W+b,fl2=(int)(gam*(t+1)+1e-9);
        int X2=W2-fl2;
        if(X2<1)continue;
        int in2 = X2<=L;
        double c3 = b? pow(3.0,-X2):0.0;
        if(instrip){
            if(in2){
                dfs(t+1,W2,1,eplen+1,epcontrib+c3,epcnt);
            } else {
                // epoch ends
                ep_len_hist[eplen<40?eplen:39]++;
                int cb=(int)(epcontrib*3); if(cb>15)cb=15; contrib_tail[cb]++;
                contrib_sum+=epcontrib; contrib_cnt++;
                dfs(t+1,W2,0,0,0.0,epcnt);
            }
        } else {
            if(in2){
                dfs(t+1,W2,1,1,c3,epcnt+1);
            } else {
                dfs(t+1,W2,0,0,0.0,epcnt);
            }
        }
    }
}
int main(int argc,char**argv){
    N=atoi(argv[1]); L=atoi(argv[2]);
    dfs(0,0,0,0,0.0,0);
    long long totep=0; for(int i=0;i<40;i++)totep+=ep_len_hist[i];
    printf("N=%d L=%d total epochs=%lld mean contrib=%.4f\n",N,L,totep,contrib_sum/(contrib_cnt?contrib_cnt:1));
    printf("epoch length tail: len  count   ratio-to-prev\n");
    long long prev=0;
    for(int i=1;i<20;i++){
        if(ep_len_hist[i]==0)break;
        printf("  %2d  %8lld   %s\n",i,ep_len_hist[i],prev?({char b[16];snprintf(b,16,"%.3f",(double)ep_len_hist[i]/prev);b;}):"");
        prev=ep_len_hist[i];
    }
    printf("epoch-count distribution per word:\n");
    for(int i=0;i<10;i++) if(kcount[i])printf("  K=%d: %lld\n",i,kcount[i]);
    printf("epoch contribution tail (units of 1/3): bin count\n");
    for(int i=0;i<12;i++) if(contrib_tail[i])printf("  [%d/3,%d/3): %lld\n",i,i+1,contrib_tail[i]);
    return 0;
}
