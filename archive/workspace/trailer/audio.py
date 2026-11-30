import numpy as np, wave
SR=44100; T=18.0
out=np.zeros(int(SR*T)); rng=np.random.default_rng(1)
def add(t,sig,g=1.0):
    i=int(t*SR); j=min(len(out),i+len(sig)); out[i:j]+=sig[:j-i]*g
def env(n,dec): return np.exp(-np.arange(n)/(SR*dec))
def snap(pitch=1.0):
    n=int(SR*0.08); tt=np.arange(n)/SR
    return (0.6*np.sin(2*np.pi*1500*pitch*tt)+0.6*rng.standard_normal(n))*env(n,0.012)+0.8*np.sin(2*np.pi*180*pitch*tt)*env(n,0.03)
def kick(g=1.0):
    n=int(SR*0.35); tt=np.arange(n)/SR; f=55+90*np.exp(-tt*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,0.12)*g
def boom():
    n=int(SR*1.5); tt=np.arange(n)/SR; f=40+120*np.exp(-tt*8)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,0.5)+0.4*rng.standard_normal(n)*env(n,0.15)
def chime(freqs,dur=1.2,g=0.3):
    n=int(SR*dur); tt=np.arange(n)/SR
    return sum(np.sin(2*np.pi*f*tt)*env(n,dur/3) for f in freqs)*g
def hit():
    n=int(SR*0.12); tt=np.arange(n)/SR
    return (rng.standard_normal(n)*0.7+np.sin(2*np.pi*2400*tt)*0.4)*env(n,0.02)
def rumble(dur):
    n=int(SR*dur); x=rng.standard_normal(n); x=np.convolve(x,np.ones(200)/200,'same')
    return x*np.linspace(0.2,1.5,n)*3
# S1
for i in range(1,13): add(i*2.1/12-0.02,snap(1+i*0.03),0.6)
add(2.1,boom(),0.9); add(2.1,chime([523,659,784,1046]),1)
# background pulse
for k in range(int((16-3)/0.5)):
    t=3+k*0.5; add(t,kick(),0.35+0.4*(k/26))
# S2
add(3.0,rumble(0.9),0.25); add(3.9,boom(),1.0)
for j,d in enumerate([0,0.25,0.5]): add(3.9+d,snap(0.8+j*0.3),0.6)
add(4.45,chime([784,988,1175,1568],1.5),1.2)
# S3
for seg,n in enumerate([15,7,18]):
    for i in range(1,n+1): add(6+seg+i*0.6/n-0.01,snap(1.1),0.35)
    add(6+seg+0.6,chime([659,880],0.5,0.25))
# S4
for i in range(6): add(9+i*0.12+0.35,kick(0.8),0.6)
# S5
for k in range(4): add(11+k*0.25,kick(),0.7)
for k in range(30): add(12+k*0.065+rng.uniform(0,0.03),hit(),0.35)
add(13.38,boom(),1.3); add(13.4,chime([392,523,659],1.0,0.4))
add(14.6,chime([523,659,784,1046],1.6,0.35))
# S6
for i in range(1,10): add(16+i*0.8/9-0.02,snap(1+i*0.04),0.5)
add(16.85,chime([523,784,1046,1318],1.2,0.35)); add(16.85,kick(),0.6)
out=out/np.max(np.abs(out))*0.85
fade=int(SR*0.4); out[-fade:]*=np.linspace(1,0,fade)
w=wave.open('audio.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
