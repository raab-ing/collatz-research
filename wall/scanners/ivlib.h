/* ivlib.h — ulp-widened interval arithmetic, positive quantities */
#ifndef IVLIB_H
#define IVLIB_H
#include <math.h>
typedef struct { double lo, hi; } iv;
static inline double dn(double x){ return nextafter(x, -HUGE_VAL); }
static inline double up(double x){ return nextafter(x, HUGE_VAL); }
static inline iv iv_add(iv a, iv b){
    iv r; r.lo = dn(dn(a.lo + b.lo)); r.hi = up(up(a.hi + b.hi)); return r;
}
static inline iv iv_mul(iv a, iv b){
    iv r; r.lo = dn(dn(a.lo * b.lo)); r.hi = up(up(a.hi * b.hi)); return r;
}
static inline iv iv_pt(double x){ iv r = { dn(x), up(x) }; return r; }
#endif
