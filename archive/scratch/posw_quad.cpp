// High-precision (pos,w) DP. __float128 accumulation, double transcendentals
// (angle precision ~1e-16/step -> ~2e-11 total phase error, negligible).
#include <bits/stdc++.h>
#include <quadmath.h>
using namespace std;
typedef __float128 flt;
static const double LN2d=0.6931471805599453, LN3d=1.0986122886681098, TWOPId=6.283185307179586;
static const double ALPHAd=1.584962500721156;
int main(int argc,char**argv){
    int Ltarget=301990, w0target=190535;
    int W = argc>1?atoi(argv[1]):6000;
    int PAD = argc>2?atoi(argv[2]):400;
    int half=W/2+PAD;
    int maxw=w0target+half+5;
    vector<flt> cnt(maxw+1), re(maxw+1), im(maxw+1);
    vector<flt> ncnt(maxw+1), nre(maxw+1), nim(maxw+1);
    cnt[0]=1.0Q; re[0]=1.0Q; im[0]=0.0Q;
    for(int pos=0;pos<Ltarget;pos++){
        int npos=pos+1;
        int c=(int)llround((double)npos/ALPHAd);
        int lo=max(0,c-half), hi=min(maxw,c+half);
        for(int w=lo;w<=hi;w++){ncnt[w]=0;nre[w]=0;nim[w]=0;}
        int mw=(int)floor((double)npos/ALPHAd)+1;
        double posln2=(double)pos*LN2d;
        int c0=(int)llround((double)pos/ALPHAd);
        int lo0=max(0,c0-half), hi0=min(maxw-1,c0+half);
        for(int w=lo0;w<=hi0;w++){
            flt cc=cnt[w]; if(cc==0)continue;
            flt fr=re[w],fi=im[w];
            if(w>=mw){ncnt[w]+=cc;nre[w]+=fr;nim[w]+=fi;}
            int nw=w+1;
            if(nw<=maxw && nw>=mw){
                // double-precision angle (sufficient: see header)
                double inc=exp(posln2-(double)w*LN3d);
                double ang=-TWOPId*inc/27.0;
                double ca=cos(ang),sa=sin(ang);
                flt caq=(flt)ca, saq=(flt)sa;
                ncnt[nw]+=cc;
                nre[nw]+=fr*caq-fi*saq;
                nim[nw]+=fr*saq+fi*caq;
            }
        }
        flt total=0; for(int w=lo;w<=hi;w++)total+=ncnt[w];
        if(total==0){fprintf(stderr,"zero total at pos %d\n",npos);return 1;}
        flt inv=1.0Q/total;
        for(int w=lo;w<=hi;w++){cnt[w]=ncnt[w]*inv;re[w]=nre[w]*inv;im[w]=nim[w]*inv;}
        for(int w=lo0;w<=hi0;w++){ if(w<lo||w>hi){cnt[w]=0;re[w]=0;im[w]=0;} }
    }
    flt p=cnt[w0target];
    if(p==0){fprintf(stderr,"w0 not reached\n");return 1;}
    flt cr=re[w0target]/p, ci=im[w0target]/p;
    char b1[128],b2[128],b3[128];
    quadmath_snprintf(b1,sizeof b1,"%.30Qg",cr);
    quadmath_snprintf(b2,sizeof b2,"%.30Qg",ci);
    double pd=(double)p; char b4[64]; snprintf(b4,sizeof b4,"%.6e",pd);
    printf("prob=%s\nchar_re=%s\nchar_im=%s\n",b4,b1,b2);
    flt edge=0; int c=(int)llround((double)Ltarget/ALPHAd);
    for(int w=max(0,c-half);w<=min(maxw,c-half+50);w++)edge+=cnt[w];
    for(int w=min(maxw,c+half-50);w<=min(maxw,c+half);w++)edge+=cnt[w];
    char b5[128]; quadmath_snprintf(b5,sizeof b5,"%.6Qg",edge);
    printf("edge_mass~%s\n",b5);
    return 0;
}
