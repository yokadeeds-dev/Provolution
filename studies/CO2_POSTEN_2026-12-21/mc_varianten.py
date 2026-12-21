# Nachrechnung zu canon/decisions/DEC_2026-12-21_co2_posten_vorschlag.md
# Gleiche Methode und Zufallsfolge wie studies/CO2_BILANZ_2026-05-28/monte_carlo.py (seed 42, N=10000).
# Erste Zeile ("heute") muss percentiles.csv exakt wiedergeben.
import numpy as np, sys
def sim(S1, impl_mean, rb_mean, s2, s3, eng, kl, n=10000):
    impl=np.clip(np.random.normal(impl_mean,0.05,n),0,1)
    s1=np.random.normal(S1,abs(S1*0.10),n)*impl
    s2v=np.random.normal(s2,abs(s2)*0.20,n)*impl
    s3v=np.random.normal(s3,abs(s3)*0.30,n)*impl
    rb=np.clip(np.random.normal(rb_mean,0.03,n),0,0.5)
    net=s1+s2v+s3v-(s1+s2v)*rb+np.random.normal(eng,0.5,n)+np.random.normal(kl,0.3,n)
    return np.percentile(net,[5,50,95])
def run(S1,S2,S3,label):
    np.random.seed(42)
    sc={"A":(0.70,0.20,S2[0],S3[0],3.0,2.0),"B":(0.75,0.15,S2[1],S3[1],2.0,1.5),"C":(0.85,0.08,S2[2],S3[2],1.0,0.5),"S":(0.50,0.30,S2[0],S3[0],5.0,3.0)}
    out=[]
    for k,v in sc.items():
        p=sim(S1,*v); out.append(f"{k}: {p[1]:+.1f} [{p[0]:+.1f},{p[2]:+.1f}] ({-p[1]/57.7*100:.1f}%)")
    print(label," | ".join(out))
run(-40.32,(-3.2,-6.0,-8.0),(-2.7,-7.6,-12.6),"heute (Kontrolle)")
run(-40.32,(-0.5,-0.9,-1.25),(0,0,0),"nur S2/S3 bereinigt")
run(-29.22,(-0.5,-0.9,-1.25),(0,0,0),"Option A streng")
run(-33.98,(-0.5,-0.9,-1.25),(0,0,0),"Option B Obergrenzen")
run(-29.22,(-3.2,-6.0,-8.0),(-2.7,-7.6,-12.6),"Option A, S2/S3 alt")
