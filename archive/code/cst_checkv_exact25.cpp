#include <cstdio>
#include <vector>
#include <cmath>
using namespace std;
// reversed walk survival: step +1 wp (1-rho) [(k+1,m)], -beta wp rho [(k,m+1)]
// height h=k-m*beta>0 cone. ratios S_T(s-1,2)/S_T(1,0).
int main(int argc,char**argv){
    int T=argc>1?atoi(argv[1]):3000;
    double alpha=log2(3.0),beta=alpha-1.0,rho=1.0/alpha;
    int K=2*T+8,M=T+8,koff=T+4;
    vector<vector<double>> S(K,vector<double>(M,0.0)),N(K,vector<double>(M,0.0));
    vector<vector<char>> pos(K,vector<char>(M,0));
    for(int k=0;k<K;k++)for(int m=0;m<M;m++){
        double h=(k-koff)-beta*m;
        pos[k][m]=h>1e-12;
        S[k][m]=pos[k][m]?1.0:0.0;
    }
    for(int t=1;t<=T;t++){
        for(int k=0;k<K;k++)for(int m=0;m<M;m++){
            if(!pos[k][m]){N[k][m]=0.0;continue;}
            double up=(k+1<K)?S[k+1][m]:0.0;
            double dn=(m+1<M)?S[k][m+1]:0.0;
            N[k][m]=(1-rho)*up+rho*dn;
        }
        swap(S,N);
        if(t%500==0)printf("t=%d S(1)=%.6e\n",t,S[1+koff][0]);
    }
    double base=S[1+koff][0];
    printf("T=%d base S(1)=%.8e\n",T,base);
    printf("ratios=V(s+1-2alpha)/V(1):\n");
    for(int s=3;s<=25;s++){
        double r=S[(s-1)+koff][2]/base;
        printf("s=%d ratio=%.6f\n",s,r);
    }
    return 0;
}
