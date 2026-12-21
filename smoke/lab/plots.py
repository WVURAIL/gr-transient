import os,sys,tempfile,warnings,traceback
warnings.simplefilter("ignore"); os.environ["MPLBACKEND"]="Agg"
import numpy as np
from scipy.io import savemat
R=os.path.abspath("rf-lab-scripts/rflab_scripts"); os.chdir(tempfile.mkdtemp()); sys.path.insert(0,R); sys.dont_write_bytecode=True
import antpy, make_all_plots as m, matplotlib.pyplot as plt
f=np.linspace(4e8,8e8,60); s=0.3*np.exp(1j*f/1e8)
def lm(n):
    open(n,"w").write("".join(f"{x:.0f} -10 5 15 5 -30 5 -12 5\n" for x in f))
def ri(n): open(n,"w").write("".join(f"{x:.0f} {z.real} {z.imag} 2 0.1 0.01 0 {z.imag} {z.real}\n" for x,z in zip(f,s)))
for n in ("a.txt","b.txt"): lm(n)
for n in ("c.txt","d.txt"): ri(n)
def nf(n): np.save(n,np.c_[f/1e6,np.full(60,20.),np.full(60,1.2)])
open("n.npy","w").write("".join(f"{x/1e6},20.0,1.2\n" for x in f)); open("ads.txt","w").write("".join(f"{x:.0f} 1.1 0.2 30 5\n" for x in f))
def t(name,fn,*a,**k):
    plt.close("all")
    try: r=fn(*a,**k); print("ok  ",name); return r
    except Exception as e:
        tb=[x for x in traceback.extract_tb(e.__traceback__) if R in x.filename][-1:]; print("FAIL",name,type(e).__name__,str(e)[:110],[(os.path.basename(x.filename),x.lineno,x.line[:90]) for x in tb])
for c in "zy": t("antpy.smith "+c,antpy.smith,1.5,c); t("plots.smith "+c,m.smith,1.5,c)
t("plots.smith labels",m.smith,1,"z",True)
t("antpy s_smith",antpy.plot_s_smith,s,"x"); t("antpy impedance",antpy.getImpedance,s); t("antpy cplx",antpy.CalcComplexImpedance,s.real,s.imag); t("antpy K",antpy.CalcKStabFactor,abs(s),abs(s),abs(s),abs(s),s,s,s,s)
for g,n in ((antpy.read_logmag_data_from_files,"a.txt"),(antpy.read_smith_data_from_files,"c.txt"),(antpy.read_nf_data_from_ADS_files,"ads.txt")): t("antpy "+g.__name__,g,n)
t("plots rect",m.plot_rectangular,f,s.real,"x","y","t"); t("plots cplx",m.plot_complex_rectangular,s); t("plots smith s",m.plot_smith,s,show_legend=False); t("plots save",m.save_all_figs,"./",["png"])
L=["a.txt","b.txt"]; I=["c.txt","d.txt"]; lab=["one","two"]; y=None
t("logmag mult",m.plt_logmag_mult,L,lab,[-40,20],[-40,20],[-40,20],[-40,20],"./"); t("logmag meas sim",m.plt_logmag_meas_sim_mult,L,L,lab*2,[-40,20],[-40,20],[-40,20],[-40,20],"./"); t("logmag range",m.plt_logmag_meas_sim_mult_freq_range,L,L,lab*2,[.4,.8],[-40,20],[-40,20],[-40,20],[-40,20],"./")
t("smith mult",m.plt_smith_mult,I,lab,"./"); t("smith meas sim",m.plt_smith_meas_sim_mult,I,I,lab*2,"./"); t("smith range",m.plt_smith_meas_sim_mult_freq_range,I,I,lab*2,"./")
t("nf meas",m.plot_nf_no_sim,["n.npy"],["one"]); t("nf meas sim",m.plot_nf_meas_and_sim,["n.npy"],["ads.txt"],["one","sim"])
t("K meas",m.plot_stab_fact_meas,I,"K",lab*2,y,"./"); t("mu",m.plot_mu_meas_sim,I,I,"mu",lab*2,y,"./")
print(len(os.listdir(".")),"files made")
