#include <stdio.h>
typedef unsigned long long u64;
static u64 T(u64 v){return (v&1)?(3*v+1)/2:v/2;}
int main(){
    u64 v=53; int par[64],W=0;
    for(int i=0;i<26;i++){par[i]=v&1;W+=par[i];v=T(v);}
    printf("53 orbit parities: ");for(int i=0;i<26;i++)putchar('0'+par[i]);printf("\n");
    // survival check W_t >= floor(t*g)+1
    double g=0.6309297535714574; int fl=0,w2=0,bad=0;
    for(int t=1;t<=26;t++){int f=(int)(g*t+1e-9); w2+=par[t-1];
        if(w2<f+1){printf("VIOLATION t=%d W=%d req=%d\n",t,w2,f+1);bad=1;}}
    printf("W_26=%d req=%d survivor=%d\n",w2,(int)(g*26+1e-9)+1,!bad);
    return 0;
}
