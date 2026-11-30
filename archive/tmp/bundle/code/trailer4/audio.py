# quiet score: a slow low drone, soft bell notes on each line, one deep swell for the blade and the summit
import numpy as np, wave
SR=44100; T=30.0; n=int(SR*T); t=np.arange(n)/SR; out=np.zeros(n); rng=np.random.default_rng(2)
def add(t0,sig,g=1.0):
    i=int(t0*SR); j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]*g
def bell(f,dur=4.0,g=.2):
    m=int(SR*dur); tt=np.arange(m)/SR; e=np.exp(-tt/(dur/4))*np.minimum(1,tt/.02)
    return (np.sin(2*np.pi*f*tt)+.4*np.sin(2*np.pi*f*2.01*tt)*np.exp(-tt*2)+.2*np.sin(2*np.pi*f*3.0*tt)*np.exp(-tt*4))*e*g
def swell(f,dur,g):
    m=int(SR*dur); tt=np.arange(m)/SR; e=np.sin(np.pi*tt/dur)**2
    return (np.sin(2*np.pi*f*tt)+.5*np.sin(2*np.pi*f*1.5*tt)+.3*np.sin(2*np.pi*f*2*tt))*e*g
lfo=.6+.4*np.sin(2*np.pi*.07*t)
out+=(np.sin(2*np.pi*55*t)+.6*np.sin(2*np.pi*82.4*t+1)+.35*np.sin(2*np.pi*110*t+2))*.10*lfo*np.minimum(1,t/3)
x=rng.standard_normal(n); k=400; air=np.convolve(x,np.ones(k)/k,'same'); out+=air*1.2*(.5+.5*np.sin(2*np.pi*.05*t+1))
A=220.0
for t0,fs in ((.5,[A]),(4.1,[A,A*1.5]),(6.6,[A*1.2]),(9.0,[A*.75,A*1.125]),(12.9,[A*1.5]),(15.3,[A,A*1.2,A*1.5]),(18.5,[A*1.2]),(19.35,[A*1.5]),(20.2,[A*1.8]),(24.0,[A*.667,A]),(27.9,[A,A*1.25,A*1.5,A*2])):
    for f in fs: add(t0,bell(f),.9)
add(14.6,swell(110,3.4,.16)); add(21.4,swell(82.4,2.2,.16)); add(23.4,swell(55,4.2,.26)); add(27.5,swell(110,2.5,.14))
# simple echo for space
d=int(SR*.33); e=np.zeros(n); e[d:]=out[:-d]*.38; e[2*d:]+=out[:-2*d]*.16; out=out+e
out=out/np.max(np.abs(out))*.8; fi=int(SR*1.0); out[:fi]*=np.linspace(0,1,fi); fo=int(SR*.9); out[-fo:]*=np.linspace(1,0,fo)
w=wave.open('audio.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
