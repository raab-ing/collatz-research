#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
// Extract phi(H): PF eigenfunction of killed E-chain.
// ways[q][H] = #extensions from (pos q, height H) to survive to m -- but that's
// position-dependent via Sturmian. For the QSD phi, use the time-averaged chain:
// e_q in {0,1} with density gamma -- approximate by the two-step (period-2?) --
// Sturmian with slope gamma is NOT periodic. BUT the killed chain's top eigenvalue
// lambda and eigenfunction phi can be obtained from the BACKWARD DP at large m:
// g[q][H] ~ lambda^{m-q} * phi(H) * (position-phase factor). Averaging over q-phase
// gives phi up to phase. Simpler: compute g[q][H] for fixed large m at several q
// and take ratio to extract lambda, then phi(H) prop to g[q][H]/lambda^{m-q}.
static double gamma; static int fl[40000];
#define EHI 200
static double g[40000][EHI+1];
int main(){
    int m=2000;
    gamma=log(2.0)/log(3.0);
    for(int t=0;t<40000;t++) fl[t]=(int)floor(gamma*t+1e-9);
    for(int H=1;H<=EHI;H++) g[m][H]=1.0;
    for(int q=m-1;q>=0;q--){int de=fl[q+1]-fl[q];for(int H=1;H<=EHI;H++){double tot=0;for(int b=0;b<=1;b++){int H2=H+b-de;if(H2>=1&&H2<=EHI)tot+=g[q+1][H2];}g[q][H]=tot;}}
    // estimate lambda from total mass ratio at consecutive q (should -> const)
    // total_q = sum_H g[q][H] ~ C lambda^{m-q}
    for(int q=m-10;q<m;q++){double s=0;for(int H=1;H<=EHI;H++)s+=g[q][H];printf("q=%d sum=%.6e\n",q,s);}
    double s1=0,s2=0;for(int H=1;H<=EHI;H++){s1+=g[m-1][H];s2+=g[m-2][H];}
    printf("lambda_est=%.8f (1-beta=%.8f -> beta=%.8f)\n",s1/s2,1-s1/s2,log(s1/s2)/log(2));
    // phi(H) prop to g[q0][H] for fixed q0 well below m: g[q0][H] ~ lambda^{m-q0} phi(H)
    int q0=m/2;
    printf("H phi(H)~g[%d][H]:\n",q0);
    double mx=0; for(int H=1;H<=EHI;H++) if(g[q0][H]>mx)mx=g[q0][H];
    for(int H=1;H<=60;H++) printf("%d %.6e\n",H,g[q0][H]);
    return 0;
}
