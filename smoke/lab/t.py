import sys,os,socket,threading,types,builtins,io,tempfile,warnings,runpy,pathlib,ctypes
warnings.simplefilter("ignore"); os.environ["MPLBACKEND"]="Agg"
import numpy as np, matplotlib; matplotlib.use("Agg")
R=os.path.abspath("rf-lab-scripts"); k=sys.argv[1]; os.chdir(tempfile.mkdtemp())
if k=="hp8970a":                                    # a pretend GPIB adapter that answers H1 with "frequency,gain,noise"
    s=socket.socket(); s.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1); s.bind(("127.0.0.1",1234)); s.listen(1); log=[]
    def serve():
        c,_=s.accept(); buf=b""; f=0
        while True:
            d=c.recv(1024)
            if not d: return
            buf+=d
            while b"\r" in buf:
                l,buf=buf.split(b"\r",1); l=l.decode(); log.append(l)
                if l.startswith("FR"): f=float(l[2:-2])
                if l=="++read eoi": c.sendall(f"{f:.6E},+20.5,+1.25\r\n".encode())
    threading.Thread(target=serve,daemon=True).start()
    m=runpy.run_path(R+"/rflab_scripts/hp8970a.py",run_name="x"); m["GPIB"].read.__globals__["GPIB"]=m["GPIB"]
    d=m["nfm_sweep"](start=10e6,stop=20e6,step=10e6,ip="127.0.0.1"); print("hp8970a",d.tolist(),log[:7])
if k=="rsa306":
    class Fn:
        def __init__(s,n): s.n=n
        def __call__(s,*a):
            if s.n=="IQBLK_GetIQData":
                for i in range(1280): a[0][2*i]=np.cos(.3*i)*1e-3; a[0][2*i+1]=np.sin(.3*i)*1e-3
            if s.n=="CONFIG_GetCenterFreq": a[0]._obj.value=100e6
            if s.n=="IQBLK_WaitForIQDataReady": a[1]._obj.value=True
            return 0
    ctypes.WinDLL=lambda n: type("D",(),{"__getattr__":lambda s,n:Fn(n)})()
    m=runpy.run_path(R+"/rflab_scripts/RSA306B_example_python_access_windows.py"); r=m["update"](0); print("rsa306 update ok",len(r),m["line3"].get_ydata().argmax()); m["next"](None); m["trigger"](None); m["less"](None); print("rsa306 buttons ok")
if k=="vna":
    class V:
        timeout=0
        def write(s,c): s.c=c
        def read(s): return "1\n" if "OPC" in s.c else "Keysight,N9952A"
        def query(s,c): return ",".join(["-1.0E+01"]*11)+"," if "DATA" in c else "x"
    pv=types.ModuleType("pyvisa"); pv.ResourceManager=lambda p: type("M",(),{"list_resources":lambda s:("USB0",),"open_resource":lambda s,a:V()})(); sys.modules["pyvisa"]=pv
    import time; time.sleep=lambda x:0
    m=runpy.run_path(R+"/legacy/vna_control.py"); print("vna",m["S21"].shape,m["S21_raw"][0],sorted(os.listdir(".")))
if k=="rsacsv":
    rows=["[Traces]","Trace 1","n,5","a,b","c,d"]+[f"{-50-i},{1e8+i*1e6}" for i in range(5)]
    op=builtins.open; builtins.open=lambda f,*a,**q: io.StringIO("\n".join(rows if "on" in str(f) else [r.replace("-5","-6") if r[0]=="-" else r for r in rows])) if "SignalVu" in str(f) else op(f,*a,**q)
    a=iter(["on.csv","off.csv"]); builtins.input=lambda p="": (print(p.strip()),next(a))[1]
    m=runpy.run_path(R+"/legacy/RSA_CSV_Processor.py"); print("rsacsv Y",m["Y"].tolist(),"nf",m["nf"][0].round(3))
if k in("logmag","smith","noise_figure","antpy","make_all_plots"):
    f=np.linspace(3e5,1.5e9,300)
    def s2p(n):
        with open(n,"w") as o:
            o.write("# Hz S RI R 50\n"); [o.write(f"{x:.1f} 0.1 0.05 5 1 0.01 0.0 0.2 -0.1\n") for x in f]
    for n in ("a_-40dBm_L.s2p","b_L.s2p","c_sim.s2p","c_Real_Imag.s2p"): s2p(n)
    open("x_nf2.txt","w").write("freq nf(2)\n"+"".join(f"{x:.6E}\t1.{i%9}\n" for i,x in enumerate(f)))
    np.save("m_hp8970b_nf.npy",np.c_[f/1e6,np.full(300,20.),np.full(300,1.2)])
    sys.argv=[k]+[os.getcwd() if a=="D" else a for a in sys.argv[2:]]; sys.path.insert(0,R+"/rflab_scripts")
    try: m=runpy.run_path(R+f"/rflab_scripts/{k}.py",run_name="__main__"); print(k,"ran; files made:",sorted(x for x in os.listdir(".") if x.endswith((".png",".pdf")))[:8],"figures",len(matplotlib.pyplot.get_fignums()))
    except SystemExit as e: print(k,"exit",e)
