import numpy as np, wave
SR=44100
rng=np.random.default_rng(11)
def nf(n): return 440*2**((n-69)/12)  # midi->Hz
def env(n,a,d): t=np.arange(n)/SR; return np.minimum(1,t/max(a,1e-4))*np.exp(-t/d)
def add(o,s,i):
    e=min(len(o),i+len(s)); 
    if i<len(o): o[i:e]+=s[:e-i]
def kick(): n=int(.35*SR);t=np.arange(n)/SR;f=45+90*np.exp(-t*30);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.18)
def snare(): n=int(.25*SR);t=np.arange(n)/SR;nz=rng.standard_normal(n);nz=nz-np.convolve(nz,np.ones(6)/6,'same');return .6*nz*np.exp(-t/.08)+.4*np.sin(2*np.pi*185*t)*np.exp(-t/.05)
def clap():
    n=int(.2*SR);nz=rng.standard_normal(n);nz=nz-np.convolve(nz,np.ones(4)/4,'same');e=np.zeros(n)
    for k in (0,.01,.02): e+=env(n,0.001,.03)*0+0
    t=np.arange(n)/SR;e=np.exp(-t/.06);[e.__setitem__(slice(int(k*SR),int(k*SR)+30),1) for k in (0,.012,.024)];return .7*nz*e
def hat(op=False): n=int((.12 if op else .04)*SR);nz=rng.standard_normal(n);nz=np.diff(np.concatenate([[0],nz]));return .25*nz*env(n,.001,.05 if op else .012)
def clank(): n=int(.4*SR);t=np.arange(n)/SR;return sum(.15*np.sin(2*np.pi*f*t) for f in (310,743,1187,1903))*np.exp(-t/.12)
def saw(f,d,harm=12): n=int(d*SR);t=np.arange(n)/SR;return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,harm))
def square(f,d,harm=9): n=int(d*SR);t=np.arange(n)/SR;return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,harm,2))
def pluck(f,d,bright=6): n=int(d*SR);t=np.arange(n)/SR;return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*k*2.5)/k for k in range(1,bright))*np.exp(-t/.4)
STYLES={
 'synthwave':dict(bpm=112,prog=[(57,[57,60,64]),(53,[53,57,60]),(48,[48,52,55]),(55,[55,59,62])],kit='synth'),
 'industrial':dict(bpm=100,prog=[(50,[50,53,57]),(50,[50,53,57]),(46,[46,50,53]),(48,[48,52,55])],kit='ind'),
 'funky':dict(bpm=120,prog=[(48,[60,64,67]),(45,[57,60,64]),(53,[53,57,60]),(55,[55,59,62])],kit='funk'),
 'corporate':dict(bpm=104,prog=[(48,[60,64,67,71]),(45,[57,60,64,67]),(41,[53,57,60,64]),(43,[55,59,62,65])],kit='corp'),
 'romantic':dict(bpm=84,prog=[(53,[65,69,72,76]),(57,[64,69,72,76]),(50,[62,65,69,72]),(55,[62,67,71,74])],kit='soft'),
}
def track(D,style):
    S=STYLES[style];bpm=S['bpm'];b=60/bpm;N=int(D*SR);dr=np.zeros(N);mus=np.zeros(N);kenv=np.zeros(N)
    nb=int(D/b)+1
    for i in range(nb):
        t=i*b;idx=int(t*SR);bar=(i//4)%4;root,ch=S['prog'][bar];kit=S['kit']
        # drums
        if kit!='soft' or i%2==0:
            k=kick()*(0.6 if kit=='soft' else 1);add(dr,k,idx);add(kenv,np.exp(-np.arange(int(.25*SR))/SR/.08),idx)
        if i%4 in (1,3):
            add(dr,(clap() if kit=='funk' else snare())*(0.4 if kit=='soft' else 0.8),idx)
        for h in range(2):
            add(dr,hat(op=(h==1 and kit in('synth','funk'))),idx+int(h*b/2*SR))
        if kit=='ind' and i%2==1: add(dr,clank(),idx+int(b/2*SR))
        # bass 8ths
        for h in range(2):
            bf=nf(root-12 if kit!='soft' else root-12)
            if kit=='funk' and h==1: bf*=2
            s=saw(bf,b/2*0.9,8)*env(int(b/2*0.9*SR),.005,.2 if kit!='soft' else .5)
            s=np.convolve(s,np.ones(12)/12,'same');add(mus,.35*s,idx+int(h*b/2*SR))
        # arp / plucks 16ths
        if kit in('synth','ind'):
            for q in range(4):
                n=ch[(i*4+q)%len(ch)]+12;add(mus,.12*square(nf(n),b/4*0.9)*env(int(b/4*.9*SR),.002,.08),idx+int(q*b/4*SR))
        elif kit in('corp','soft'):
            if i%2==0:
                for j,n in enumerate(ch):add(mus,.12*pluck(nf(n),b*2),idx+int(j*0.03*SR))
        elif kit=='funk':
            for q in (0,3):
                for n in ch:add(mus,.08*pluck(nf(n+12),b/2,4),idx+int(q*b/4*SR))
        # pad on bar start
        if i%4==0:
            d=b*4;n=int(d*SR);tt=np.arange(n)/SR;pad=sum(np.sin(2*np.pi*nf(m)*tt)+.5*np.sin(2*np.pi*nf(m)*1.003*tt) for m in ch)
            pad*=np.minimum(1,tt/.4)*np.minimum(1,(d-tt)/.4);add(mus,(.05 if kit!='soft' else .09)*pad,idx)
    duck=1-0.55*np.clip(kenv,0,1)
    out=dr*0.55+mus*duck
    return out/np.abs(out).max()
def read(p):
    with wave.open(p) as f: a=np.frombuffer(f.readframes(f.getnframes()),np.int16).reshape(-1,f.getnchannels())[:,0]/32767
    return a
def write(p,a):
    a=a/np.abs(a).max()*.9;pcm=(a*32767).astype(np.int16)
    with wave.open(p,'wb') as f:f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes(np.stack([pcm,pcm],1).tobytes())
def mix(D,style,sfx=None,music_vol=.55,sfx_vol=.85,fade_in=.3):
    m=track(D,style);N=len(m)
    m[:int(fade_in*SR)]*=np.linspace(0,1,int(fade_in*SR));m[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))
    o=music_vol*m
    if sfx is not None:
        s=np.zeros(N);s[:min(N,len(sfx))]=sfx[:N];o=o+sfx_vol*s
    return o

# ---------- estilos nuevos (2026-12-09): para que las fichas no suenen siempre igual ----------
def _ep(f,d):  # piano eléctrico tipo Rhodes
    n=int(d*SR);t=np.arange(n)/SR
    return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*6)+.15*np.sin(2*np.pi*3.01*f*t)*np.exp(-t*9))*np.exp(-t/1.4)*np.minimum(1,t/.008)
def _strum(fs,d,gap=.018):
    n=int(d*SR);o=np.zeros(n)
    for j,f in enumerate(fs): add(o,pluck(f,d,7)*.8,int(j*gap*SR))
    return o
def _sub(f,d): n=int(d*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*f*t)*np.exp(-t/.35)*np.minimum(1,t/.01)
NEW={'lofi':dict(bpm=78,prog=[(50,[62,65,69,72]),(55,[59,62,65,69]),(48,[60,64,67,71]),(57,[60,64,67,69])]),
     'tech':dict(bpm=122,prog=[(45,[57,60,64]),(45,[57,60,64]),(41,[53,57,60]),(43,[55,59,62])]),
     'cinematic':dict(bpm=70,prog=[(38,[62,65,69]),(46,[58,62,65]),(41,[60,65,69]),(43,[59,62,67])]),
     'acoustic':dict(bpm=96,prog=[(43,[55,59,62,67]),(40,[52,55,59,64]),(36,[48,52,55,60]),(38,[50,54,57,62])])}
def track_new(D,style):
    S=NEW[style];b=60/S['bpm'];N=int(D*SR);dr=np.zeros(N);mus=np.zeros(N);nb=int(D/b)+1
    if style=='lofi':  # crepitar de vinilo
        cr=rng.standard_normal(N)*.004;pops=rng.random(N)<.00012;cr[pops]+=rng.standard_normal(pops.sum())*.25;dr+=cr
    for i in range(nb):
        t=i*b;idx=int(t*SR);bar=(i//4)%4;root,ch=S['prog'][bar]
        if style=='lofi':
            if i%4 in(0,2) or (i%8==3):add(dr,.8*kick(),idx+int(.03*SR*(i%2)))
            if i%4 in(1,3):add(dr,.45*snare(),idx+int(.02*SR))
            for h in range(2):add(dr,.6*hat(),idx+int((h*.5+.04*h)*b*SR))
            if i%4==0:
                for j,n in enumerate(ch):add(mus,.11*_ep(nf(n),b*4),idx+int(j*.025*SR))
            if i%2==0:add(mus,.35*_sub(nf(root-12),b*1.8),idx)
        elif style=='tech':
            add(dr,.9*kick(),idx)
            for h in range(4):add(dr,.5*hat(op=(h==2)),idx+int(h*b/4*SR))
            if i%4 in(1,3):add(dr,.35*clap(),idx)
            for q in range(4):
                n=ch[(i*4+q)%len(ch)]+(12 if q%2 else 24);add(mus,.06*square(nf(n),b/4*.8)*env(int(b/4*.8*SR),.002,.05),idx+int(q*b/4*SR))
            add(mus,.28*_sub(nf(root-12),b*.9),idx+int(b/2*SR))
        elif style=='cinematic':
            if i%4==0:
                d=b*4;n=int(d*SR);tt=np.arange(n)/SR;pad=sum(np.sin(2*np.pi*nf(m)*tt)+.6*np.sin(2*np.pi*nf(m)*1.004*tt)+.3*np.sin(2*np.pi*nf(m-12)*tt) for m in ch)
                pad*=np.minimum(1,tt/1.2)*np.minimum(1,(d-tt)/1.0);add(mus,.06*pad,idx);add(dr,.9*_sub(nf(root-24),2.5),idx)
            add(mus,.13*pluck(nf(ch[i%len(ch)]+12),b*2,3),idx)
            if i%8==4:add(dr,.5*clank(),idx)
        elif style=='acoustic':
            pat=[(0,1),(.5,.6),(1,.9),(1.5,.6)]
            for (o,v) in pat:
                fs=[nf(n) for n in ([root]+ch)] if o in(0,1) else [nf(n) for n in ch][::-1]
                add(mus,.10*v*_strum(fs,b*.9,.014 if o in(0,1) else .009),idx+int(o*b/2*SR*1))
            add(dr,.35*hat(op=False),idx+int(b/2*SR))
            if i%2==0:add(dr,.45*kick(),idx)
    out=dr*.55+mus;return out/np.abs(out).max()
_old_track=track
def track(D,style):
    return track_new(D,style) if style in NEW else _old_track(D,style)
FICHA_ROTATION=['corporate','industrial']  # Samuel 2026-12-09: solo le gustan estos dos
def style_for(n): return FICHA_ROTATION[n%len(FICHA_ROTATION)]

# ---------- estilos suaves para "Te lo mando así" (2026-12-19): originales, sin percusión ----------
def _piano(f,d):  # piano suave: armónicos que se apagan + ataque blando
    n=int(d*SR);t=np.arange(n)/SR
    s=sum(np.sin(2*np.pi*f*k*t*(1+.0004*k))*np.exp(-t*(.9+k*.9))/k**1.4 for k in range(1,7))
    return s*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.25)
def _strings(fs,d):
    n=int(d*SR);t=np.arange(n)/SR;vib=1+.003*np.sin(2*np.pi*5*t)
    s=sum(np.sin(2*np.pi*f*vib*t)+.5*np.sin(2*np.pi*f*1.003*t)+.25*np.sin(2*np.pi*2*f*t) for f in fs)
    return s*np.minimum(1,t/1.5)*np.minimum(1,(d-t)/1.2)
def _bell(f,d):  # cajita de música
    n=int(d*SR);t=np.arange(n)/SR
    return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*4)+.2*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*8))*np.exp(-t/1.1)*np.minimum(1,t/.003)
def _reverb(x,mix=.35):  # eco suave tipo sala
    o=x.copy()
    for dl,g in((.031,.5),(.047,.42),(.071,.35),(.113,.28),(.157,.2),(.211,.14),(.293,.09)):
        k=int(dl*SR);o[k:]+=g*mix*x[:-k]
    return o
SOFT={'romantico':dict(bpm=64,prog=[(40,[64,68,71]),(47,[63,66,71]),(37,[61,64,68]),(45,[61,64,69])],
                       mel=[76,75,73,71, 73,71,68,66, 68,69,71,73, 71,-1,69,68]),
      'cajita':dict(bpm=76,prog=[(48,[60,64,67]),(45,[57,60,64]),(41,[57,60,65]),(43,[55,59,62])],
                    mel=[79,76,77,79, 81,79,76,-1, 77,76,74,72, 74,76,74,-1])}
def track_soft(D,style):
    S=SOFT[style];b=60/S['bpm'];N=int(D*SR);mus=np.zeros(N);nb=int(D/b)+1
    for i in range(nb):
        idx=int(i*b*SR);bar=(i//4)%4;root,ch=S['prog'][bar];m=S['mel'][i%16]
        if style=='romantico':
            if i%4==0:
                add(mus,.05*_strings([nf(x) for x in ch],b*4),idx);add(mus,.30*_piano(nf(root-12),b*4),idx)
            arp=[ch[0],ch[1],ch[2],ch[1]+12-12]
            for q in range(2): add(mus,.16*_piano(nf(arp[(i*2+q)%4]),b*1.6),idx+int(q*b/2*SR))
            if i>=8 and m>0: add(mus,.22*_piano(nf(m),b*1.8),idx)
        else:
            if i%4==0: add(mus,.04*_strings([nf(x) for x in ch],b*4),idx);add(mus,.18*_piano(nf(root-12),b*4),idx)
            if m>0: add(mus,.2*_bell(nf(m),b*1.5),idx)
            if i%2==1: add(mus,.07*_bell(nf(ch[i%3]+12),b),idx+int(b/2*SR))
    out=_reverb(mus);return out/np.abs(out).max()
_old_track2=track
def track(D,style):
    return track_soft(D,style) if style in SOFT else _old_track2(D,style)
