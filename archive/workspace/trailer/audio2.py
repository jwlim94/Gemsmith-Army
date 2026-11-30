import numpy as np, wave
exec(open('audio.py').read().split('# S1')[0].replace('T=18.0','T=30.0'))
for i in range(1,13): add(i*2.1/12-0.02,snap(1+i*0.03),0.6)
add(2.1,boom(),0.9); add(2.1,chime([523,659,784,1046]),1)
for k in range(int((26-3)/0.5)):
    t=3+k*0.5; add(t,kick(),0.3+0.35*(k/46))
add(3.0,rumble(0.9),0.25); add(3.9,boom(),1.0)
for j,d in enumerate([0,0.25,0.5]): add(3.9+d,snap(0.8+j*0.3),0.6)
add(4.45,chime([784,988,1175,1568],1.5),1.2)
for seg,n in enumerate([15,7,18]):
    for i in range(1,n+1): add(6+seg+i*0.6/n-0.01,snap(1.1),0.35)
    add(6+seg+0.6,chime([659,880],0.5,0.25))
for i in range(6): add(9+i*0.15+0.35,kick(0.8),0.6)
# PvE 12-18
for k in range(4): add(12+k*0.2,kick(),0.5)
for k in range(22): add(12.8+k*0.07+rng.uniform(0,0.03),hit(),0.3)
for dt in [0.9,1.2,1.3,1.5,1.8,2.1]: add(12+dt,snap(0.6),0.6)
add(14.3,rumble(0.9),0.35); add(15.1,boom(),0.6)
add(15.4,boom(),1.2); add(15.42,chime([392,523,659],1.0,0.4))
for j in range(3): add(16.3+j*0.12,snap(1.3+j*0.2),0.5)
add(16.6,chime([784,988,1175,1568],1.2,0.6))
# PvP 18-26
add(18.3,boom(),0.6); add(18.32,chime([330,415],0.8,0.3))
for k in range(4): add(19.2+k*0.22,kick(),0.7)
for k in range(32): add(20.1+k*0.07+rng.uniform(0,0.03),hit(),0.32)
add(22.3,boom(),1.3); add(22.32,chime([392,523,659],1.0,0.4))
add(23.4,chime([523,659,784,1046],1.6,0.4))
add(24.0,chime([659,784,988,1318],1.5,0.35))
# logo 26-30
for i in range(1,10): add(26+i*0.8/9-0.02,snap(1+i*0.04),0.5)
add(26.85,chime([523,784,1046,1318],2.0,0.4)); add(26.85,kick(),0.7)
out=out/np.max(np.abs(out))*0.85
fade=int(SR*0.6); out[-fade:]*=np.linspace(1,0,fade)
w=wave.open('audio2.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
