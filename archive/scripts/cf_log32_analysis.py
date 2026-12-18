import mpmath as mp
mp.mp.dps = 2500
p = mp.log(2)/mp.log(3)

# CF partial quotients
NTERMS = 400
x = p; a=[]
for i in range(NTERMS):
    ai=int(mp.floor(x)); a.append(ai)
    frac=x-ai
    if frac==0: break
    x=1/frac

# correct convergent recurrence
hm2,hm1=mp.mpf(0),mp.mpf(1); km2,km1=mp.mpf(1),mp.mpf(0)
Ps=[];Qs=[]
for ai in a:
    h=ai*hm1+hm2; k=ai*km1+km2
    Ps.append(int(h)); Qs.append(int(k))
    hm2,hm1=hm1,h; km2,km1=km1,k
print("convergent denominators (first 12):", Qs[:12])
print("check 485,1054 present:", 485 in Qs, 1054 in Qs)
print("num terms:", len(a), " max partial quotient:", max(a), "at", a.index(max(a)))
print("largest Q digits:", mp.nstr(mp.log10(Qs[-1]),7))

# alternating series. drop duplicate/leading small denominators; convergents P_j/Q_j for j>=1
# s_j = sign(p - P_j/Q_j). error alternates.
def sign_err(P,Q):
    return 1 if p*Q-P>0 else -1
terms=[]
js=[]
for j in range(1,len(Qs)-1):
    if Qs[j]==Qs[j-1]:  # skip duplicate denom
        continue
    sj=sign_err(Ps[j],Qs[j])
    v=sj*(mp.sqrt(Qs[j+1])/Qs[j])
    terms.append((j,sj,v,Qs[j],a[j+1] if j+1<len(a) else None))
    js.append(j)
print()
print("signs of first 10 errors:", [sign_err(Ps[j],Qs[j]) for j in range(1,11)])
print("first 8 signed terms:", [(t[0],t[1],mp.nstr(t[2],5)) for t in terms[:8]])

# partial sums
s=mp.mpf(0); mx=mp.mpf(0); argmx=0
partials=[]
for idx,(j,sj,v,Q,anext) in enumerate(terms):
    s+=v; partials.append((j,s))
    if abs(s)>mx: mx=abs(s); argmx=j
print()
print("num alternating terms:", len(terms))
print("final partial sum:", mp.nstr(s,8))
print("max |partial sum|:", mp.nstr(mx,8), "at convergent index", argmx)

# magnitude decay of terms
mags=[abs(t[2]) for t in terms]
import statistics
print()
print("largest single |term|:", mp.nstr(max(mags),6), "at index", terms[mags.index(max(mags))][0])
# log10 of term magnitudes over position
lg=[float(mp.log10(m)) for m in mags]
half=len(lg)//2
print("mean log10|term| first half:", round(sum(lg[:half])/half,3), " second half:", round(sum(lg[half:])/(len(lg)-half),3))
# large partial quotients and their effect
big=[(i,a[i]) for i in range(len(a)) if a[i]>50]
print()
print("partial quotients > 50 (index, value):", big[:20])
# For each large quotient, the term sqrt(Q_{j+1})/Q_j magnitude
print()
print("Are terms decaying? last 10 |terms|:", [mp.nstr(m,4) for m in mags[-10:]])
