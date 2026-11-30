import numpy as np, wave
exec(open('/home/claude/trailer/audio.py').read().split('# S1')[0].replace('T=18.0','T=30.0'))
# s1 0-4 story
add(.3,boom(),.7); add(.3,chime([196,294],2.0,.25)); add(1.7,boom(),.9); add(1.7,chime([220,330],2.0,.25))
# s2 4-8 climb: rising pulse
for k in range(8): add(4+k*.5,kick(),.3+.05*k)
add(4.0,chime([392,523],1.2,.2)); add(6.0,chime([440,587],1.2,.2)); add(7.4,rumble(.6),.2)
# s3 8-12.5 gems: a snap per gem, a chime per tier
for r in range(4):
    for c in range(8): add(8.25+r*.75+c*.05,snap(1+r*.18+c*.03),.4)
    add(8.25+r*.75+.4,chime([[523,659],[587,784],[659,880,1046],[784,988,1175,1568]][r],.8,.25+.05*r))
# s4 12.5-17 swords
for n in range(8): add(12.8+n*.36+.28,hit(),.45+.05*n); add(12.8+n*.36+.28,kick(.8),.4+.05*n)
add(15.7,chime([784,988,1175,1568],1.4,.4))
# s5 17-23 soldiers: three attack loops (hit at ~38-50% of each 1.6 s loop)
for k in range(3):
    b=17+k*1.9
    add(b+.60,hit(),.7); add(b+.60,kick(),.6); add(b+.72,snap(1.6),.5); add(b+.80,hit(),.55); add(b+.82,chime([880,1175],.5,.2))
    for j in range(4): add(b+j*.4,kick(.6),.3)
# s6 23-27 guardian
add(23.0,rumble(1.0),.3); add(23.9,boom(),1.1); add(23.92,chime([196,233,294],1.6,.35)); add(25.6,boom(),.8)
# s7 27-30 logo
for c in range(8): add(27.15+c*.06,snap(1.2+c*.06),.45)
add(27.7,kick(),.8); add(27.7,chime([523,784,1046,1318],2.2,.4)); add(28.2,chime([659,988,1318],1.8,.25))
out=out/np.max(np.abs(out))*.85; fade=int(SR*.6); out[-fade:]*=np.linspace(1,0,fade)
w=wave.open('audio.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
