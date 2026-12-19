# Original synthesized soundtrack, 30s, 118 BPM, F# minor-ish lo-fi tech groove. No copyrighted material.
# UI sounds are synced to the on-screen interactions: slider drags (ticks), preset taps (pops), COPY (success chime).
import numpy as np, wave
SR=44100; D=30.0; n=int(SR*D); t=np.arange(n)/SR; bpm=118; beat=60/bpm; out=np.zeros(n); rs=np.random.RandomState(3)
def add(sig,start,g=1.0):
    i=int(start*SR)
    if i<0 or i>=n: return
    j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]*g
def kick():
    x=np.arange(int(.3*SR))/SR; f=120*np.exp(-x*22)+45; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*9)*.9
def snap():
    x=np.arange(int(.15*SR))/SR; return rs.randn(len(x))*np.exp(-x*30)*.17
def hat():
    x=np.arange(int(.04*SR))/SR; return rs.randn(len(x))*np.exp(-x*90)*.07
def keys(fr):
    x=np.arange(int(.45*SR))/SR; return (np.sin(2*np.pi*fr*x)+.3*np.sin(2*np.pi*fr*2*x))*np.exp(-x*5)*.09
def tick(fr=2200):
    x=np.arange(int(.03*SR))/SR; return np.sin(2*np.pi*fr*x)*np.exp(-x*120)*.18
def pop():
    x=np.arange(int(.14*SR))/SR; return np.sin(2*np.pi*np.cumsum(500+700*np.exp(-x*30))/SR)*np.exp(-x*24)*.3
def chime():
    x=np.arange(int(.7*SR))/SR; return (np.sin(2*np.pi*880*x)+np.sin(2*np.pi*1320*x)*.7+np.sin(2*np.pi*1760*x)*.45)*np.exp(-x*5)*.17
def whoosh(d=.7):
    x=np.arange(int(d*SR))/SR; return rs.randn(len(x))*np.sin(np.pi*x/d)**2*.1
chords=[[92.5,110,138.6],[73.4,92.5,110],[110,138.6,164.8],[82.4,103.8,123.5]]   # F#m D A E
bar=4*beat
for b in range(int(D/bar)+1):
    s=b*bar
    if s>=D: break
    c=chords[b%4]; x=np.arange(int(min(bar,D-s)*SR))/SR; env=np.minimum(1,x/.2)*np.minimum(1,(bar-x)/.3)
    add(sum(np.sin(2*np.pi*f*4*x)+.4*np.sin(2*np.pi*f*4*1.004*x) for f in c)*.03*env,s); add(np.sin(2*np.pi*c[0]*x)*.26*env,s)
for k in range(int(D/beat)):
    s=k*beat; c=chords[(k//4)%4]
    add(kick(),s); add(hat(),s+beat/2)
    if k%4 in(1,3): add(snap(),s)
    if s>=2.7: add(keys(c[k%3]*4),s); add(keys(c[(k+2)%3]*8),s+beat/2,.6)
# UI sounds synced to the interactions in reel.html
D_=[(.6,2.2),(6.4,8.0),(8.4,9.2),(9.8,11.2),(11.5,12.1),(12.6,13.8),(14.0,14.5),(18.4,19.4),(25.7,26.3),(26.6,27.2),(27.5,28.1),(28.4,29.0)]
for a,b in D_:
    k=0
    while a+k*.07<b: add(tick(1800+ (k%8)*120),a+k*.07); k+=1
for tt in (15.0,16.4,17.8): add(pop(),tt)
add(pop(),20.95); add(chime(),21.0)
for tt in (2.7,14.6,18.6,25.3): add(whoosh(),tt-.3)
out/=np.max(np.abs(out))*1.1; out*=np.minimum(1,(D-t)/1.2)
w=wave.open('music.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
