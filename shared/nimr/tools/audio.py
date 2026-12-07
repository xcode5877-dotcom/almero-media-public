import numpy as np, wave, json, sys
sr=44100
def mtof(m): return 440*2**((m-69)/12)
def oud(f,d,amp):
    t=np.arange(int(sr*d))/sr
    s=sum(np.sin(2*np.pi*f*m*t)*np.exp(-t*(2.5+m*1.2))/m**1.3 for m in (1,2,3,4,5,6))
    return amp*s*np.minimum(1,t/0.003)
def pad(f,d,amp):
    t=np.arange(int(sr*d))/sr
    s=sum(np.sin(2*np.pi*f*m*t+0.4*np.sin(2*np.pi*0.15*t))/m**2 for m in (1,2,3))
    return amp*s*np.minimum(1,t/1.0)*np.minimum(1,(d-t)/1.0)
def daf(kind,amp):
    t=np.arange(int(sr*0.5))/sr; rng=np.random.default_rng(7)
    if kind=='dum': s=np.sin(2*np.pi*(70+50*np.exp(-t*25))*t)*np.exp(-t*8)
    else: s=rng.normal(0,1,len(t))*np.exp(-t*30)*0.5+np.sin(2*np.pi*420*t)*np.exp(-t*25)*0.3
    return amp*s
def sfx(kind):
    rng=np.random.default_rng(3)
    if kind=='whoosh':
        d=0.55;t=np.arange(int(sr*d))/sr;n=rng.normal(0,1,len(t))
        # sweep via moving average of varying width
        env=np.sin(np.pi*t/d)**2; out=np.zeros_like(n); acc=0
        a=np.linspace(0.02,0.35,len(t))
        for i in range(len(t)): acc+=a[i]*(n[i]-acc); out[i]=acc
        return 0.55*out/np.abs(out).max()*env
    if kind=='pop':
        t=np.arange(int(sr*0.09))/sr;return 0.35*np.sin(2*np.pi*(900-500*t/0.09)*t)*np.exp(-t*45)
    if kind=='tick': # pen tick + soft gold click
        t=np.arange(int(sr*0.12))/sr;n=rng.normal(0,1,len(t))*np.exp(-t*90)*0.4
        return 0.5*(n+np.sin(2*np.pi*1800*t)*np.exp(-t*60)*0.4)
    if kind=='end': # paper + chime
        t=np.arange(int(sr*1.6))/sr
        ch=sum(np.sin(2*np.pi*f*t)*np.exp(-t*2.2) for f in (1046.5,1318.5,1568))/3
        return 0.3*ch+sfx('whoosh').tolist().__len__()*0 + 0
def build(dur,bpm,seed,prog,cues,out):
    rng=np.random.default_rng(seed); L=int(sr*dur); mix=np.zeros(L+sr*4)
    beat=60/bpm; bar=4*beat; t=0;i=0
    scale=[0,1,4,5,7,8,10]  # hijaz-ish
    while t<dur:
        root=prog[i%len(prog)]; p=int(t*sr)
        x=pad(mtof(root-12),bar*1.05,.05); mix[p:p+len(x)]+=x; x=pad(mtof(root-5),bar*1.05,.03); mix[p:p+len(x)]+=x
        for k in range(8):
            if rng.random()<0.7:
                q=p+int(k*beat/2*sr); m=root+scale[rng.integers(len(scale))]+12
                x=oud(mtof(m),1.0,.07); mix[q:q+len(x)]+=x
        if t>3.5:
            for k,kind in ((0,'dum'),(1.5,'tak'),(2,'dum'),(3,'tak'),(3.5,'tak')):
                q=p+int(k*beat*sr); x=daf(kind,.16 if kind=='dum' else .07); mix[q:q+len(x)]+=x
        t+=bar;i+=1
    mix=mix[:L]; f=int(sr*2.5); mix[-f:]*=np.linspace(1,0,f)
    for dl,g in ((0.13,.25),(0.29,.15)):
        d=int(dl*sr); mix[d:]+=g*mix[:-d]
    mix=mix/np.abs(mix).max()*0.55
    fx=np.zeros(L+sr*2)
    for ct,k in cues:
        x=sfx('whoosh') if k=='whoosh' else sfx(k)
        if k=='end': x=np.concatenate([sfx('whoosh')[:int(sr*.5)]*0.8,np.zeros(1)]) ; x2=sfx('end')
        q=int(ct*sr)-(int(sr*0.3) if k in('whoosh','end') else 0); q=max(q,0)
        fx[q:q+len(x)]+=x[:len(fx)-q]
        if k=='end': q2=int((ct+0.3)*sr); fx[q2:q2+len(x2)]+=x2[:len(fx)-q2]
    st=mix+fx[:L]*0.8
    st=st/np.abs(st).max()*0.89
    S=np.stack([st,np.roll(st,220)],1)
    w=wave.open(out,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((S*32767).astype(np.int16).tobytes());w.close()
dur,bpm,seed,cf,out=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]
prog=[50,48,46,48] if seed%2 else [52,50,48,47]
build(dur,bpm,seed,prog,json.load(open(cf)),out)
