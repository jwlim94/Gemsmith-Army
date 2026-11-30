import subprocess, os, sys
from scenes2 import *
which=sys.argv[1:] or [n for n,_,_ in SCENES]
for name,fn,dur in SCENES:
    if name not in which: continue
    n=int(round(dur*FPS)); tmp=f'{name}.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',str(FPS),tmp],stdin=subprocess.PIPE)
    for f in range(n): p.stdin.write(fn(f).tobytes())
    p.stdin.close()
    if p.wait()==0: os.replace(tmp,f'{name}.mp4'); print(name,'done')
