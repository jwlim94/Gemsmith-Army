# background music (synthesised): A minor, 80 bpm. sparse opening -> arpeggio -> drums for the battle -> hush at the summit -> lift at the open gate
import numpy as np, wave
SR=44100; T=45.0; n=int(SR*T); out=np.zeros(n); rng=np.random.default_rng(2); BEAT=.75
def add(t0,sig,g=1.0):
    i=int(t0*SR)
    if i>=n or i<0: return
    j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]*g
N=lambda m:440*2**((m-69)/12)
def pluck(m,dur=1.6):
    k=int(SR*dur); tt=np.arange(k)/SR; f=N(m); e=np.exp(-tt/(dur/5))*np.minimum(1,tt/.004)
    return (np.sin(2*np.pi*f*tt)+.5*np.sin(2*np.pi*2*f*tt)*np.exp(-tt*3)+.25*np.sin(2*np.pi*3*f*tt)*np.exp(-tt*6)+.1*np.sin(2*np.pi*4*f*tt)*np.exp(-tt*9))*e
def pad(ms,dur):
    k=int(SR*dur); tt=np.arange(k)/SR; e=np.minimum(1,tt/.9)*np.minimum(1,(dur-tt)/.9); s=0
    for m in ms:
        f=N(m)
        for dt in (-.35,0,.35): s=s+np.sin(2*np.pi*(f*(1+dt/100))*tt+dt)+.3*np.sin(2*np.pi*2*f*(1+dt/100)*tt)
    return s*e/len(ms)/3
def bass(m,dur):
    k=int(SR*dur); tt=np.arange(k)/SR; f=N(m); return (np.sin(2*np.pi*f*tt)+.3*np.sin(2*np.pi*2*f*tt))*np.minimum(1,tt/.02)*np.exp(-tt/(dur*.8))
def kick(g=1.0):
    k=int(SR*.35); tt=np.arange(k)/SR; f=48+120*np.exp(-tt*30); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt/.11)*g
def hat(g=1.0):
    k=int(SR*.06); tt=np.arange(k)/SR; x=rng.standard_normal(k); x=x-np.convolve(x,np.ones(6)/6,'same'); return x*np.exp(-tt/.012)*g
def tom(g=1.0):
    k=int(SR*.4); tt=np.arange(k)/SR; f=90+70*np.exp(-tt*18); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt/.16)*g
def tick(p=1.0):
    k=int(SR*.09); tt=np.arange(k)/SR; return (rng.standard_normal(k)*.5+np.sin(2*np.pi*1900*p*tt)*.5)*np.exp(-tt/.018)
def glass(g=1.0):
    k=int(SR*1.2); tt=np.arange(k)/SR; return sum(np.sin(2*np.pi*f*tt)*np.exp(-tt/(.15+.1*i)) for i,f in enumerate((2093,2637,3136,3951,4699)))*.12*g+rng.standard_normal(k)*np.exp(-tt/.05)*.3*g
CH=dict(Am=(57,60,64),F=(53,57,60),C=(48,52,55),G=(55,59,62),Em=(52,55,59),Dm=(50,53,57)); ROOT=dict(Am=45,F=41,C=36,G=43,Em=40,Dm=38)
BARS=['Am','F','C','G','Am','F','C','G','Am','F','Dm','Em','F','C','G']          # 15 bars x 3 s = 45 s
for b,c in enumerate(BARS):
    t0=b*4*BEAT; tri=CH[c]; lvl=[.5,.6,.75,.85,.9,.9,.95,1,1,1,1,.9,.35,.9,1][b]
    add(t0,pad(tri,4*BEAT+.6),.16*(1.25 if b>=13 else 1))
    if b>=1: add(t0,bass(ROOT[c],4*BEAT),.34*lvl)
    if 2<=b<12 or b>=13:                                   # arpeggio, eighth notes
        pat=[0,1,2,1,0,2,1,2]; up=12
        for i,p in enumerate(pat): add(t0+i*BEAT/2,pluck(tri[p]+up+(12 if (i==4 and b%2) else 0)),.10*lvl)
    if b<2 or b==12:                                       # lone notes
        for i,p in ((0,0),(2,2),(3,1)): add(t0+i*BEAT,pluck(tri[p]+12,2.4),.16)
    mel={4:[76,None,74,72],5:[72,None,69,None],6:[67,None,72,76],7:[74,None,71,None],13:[79,None,76,72],14:[74,None,79,None]}.get(b)
    if mel:
        for i,mn in enumerate(mel):
            if mn: add(t0+i*BEAT,pluck(mn,2.2),.17)
    if 9<=b<=11:                                           # battle: drums
        for i in range(4): add(t0+i*BEAT,kick(),.55); add(t0+i*BEAT+BEAT/2,hat(),.18); add(t0+i*BEAT,hat(),.10)
        add(t0+1*BEAT,tom(),.30); add(t0+3*BEAT,tom(),.30); add(t0+3.5*BEAT,tom(.8),.26)
    if b in (7,8): 
        for i in range(4): add(t0+i*BEAT,kick(.7),.30+.05*(b-7))
    if b>=13:
        for i in (0,2): add(t0+i*BEAT,kick(),.40)
# gentle echo, then sound effects on top (dry)
d=int(SR*BEAT*.75); e=np.zeros(n); e[d:]=out[:-d]*.30; e[2*d:]+=out[:-2*d]*.12; out=out+e; music=out.copy(); out[:]=0
add(6.96,tick(1.2),.8); add(6.96,kick(),.6)
for c in range(8): add(9.65+c*.07,tick(1+c*.07),.30)
for tw,m in ((10.55,84),(11.05,88),(11.55,91)): add(tw,pluck(m,1.2),.22); add(tw,tick(1.6),.25)
for k_ in range(8): add(12.85+k_*.22,tick(1+k_*.05),.30)
add(14.85,pluck(81,1.6),.2); add(18.5,glass(),.8)
for ht in (20.26,20.96,21.66): add(ht,pluck(76,1.2),.16)
for ht in np.arange(26.63,30.3,.495): add(ht,tick(1.0),.45)
add(31.5,tick(.6),.9); add(31.5,pluck(93,.7),.35); add(33.25,pluck(88,1.4),.3); add(33.25,tick(1.8),.35); add(34.75,glass(),1.1); add(34.75,kick(),.9)
sfx=out.copy(); out=music/np.max(np.abs(music))*.72+sfx*.5
out=out/np.max(np.abs(out))*.85; fi=int(SR*.8); out[:fi]*=np.linspace(0,1,fi); fo=int(SR*1.4); out[-fo:]*=np.linspace(1,0,fo)
w=wave.open('audio.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close(); print('audio ok')
