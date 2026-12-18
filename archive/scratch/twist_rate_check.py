import sys, math
sys.path.insert(0,'scratch')
from sig_Phi_expansion import logC_logD, upper_records
RHO=math.log(2)/math.log(3)
H2=-(RHO*math.log(RHO)+(1-RHO)*math.log(1-RHO))/math.log(2)
MU=2.0**H2; logMU=math.log(MU)
print("MU=%.10f logMU=%.6f"%(MU,logMU))
recs=upper_records(20000,26000)
print("records",len(recs),"k",recs[0][0],"..",recs[-1][0])
for s in [3,8]:
    print("\n=== s=%d ==="%s)
    print("  k        L      c*L^1.5    |d|*L^1.5   |Phi|      arg(Phi)")
    for (k,d) in recs:
        L=k-1-s; w0=d-2; m=w0
        if m<=0 or L<=0: continue
        H=int(4.0*math.sqrt(m))+8
        logC,lDr,lDi=logC_logD(k,d,L,m,H)
        if logC<-1e200: continue
        c=math.exp(logC-L*logMU)
        dm=math.exp(lDr-L*logMU)
        phi_re=math.exp(lDr-logC)*math.cos(lDi); phi_im=math.exp(lDr-logC)*math.sin(lDi)
        ph=complex(phi_re,phi_im)
        print("  %6d %6d  %9.4f  %9.4f  %8.4f  %8.4f"%(k,L,c*L**1.5,dm*L**1.5,abs(ph),math.atan2(ph.imag,ph.real)))
