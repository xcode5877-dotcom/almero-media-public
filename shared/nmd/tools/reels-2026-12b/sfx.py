"""مؤثرات صوت NMD (كليك، نوتيفيكيشن، glitch، كيبورد) فوق الموسيقى. كله مولّد بالكود، بدون حقوق.
usage: python3 sfx.py music.wav out.wav "glitch:0,3;click:14.4;notif:12.5;type:8.3-12.8"
"""
import sys, wave, numpy as np
SR = 44100
src, out, spec = sys.argv[1:4]
w = wave.open(src); ch = w.getnchannels(); n = w.getnframes()
a = np.frombuffer(w.readframes(n), np.int16).astype(float).reshape(-1, ch) / 32768
rng = np.random.default_rng(7)
def env(m, d): x = np.arange(m) / SR; return np.exp(-x / d)
def click():
    m = int(.03 * SR); return rng.standard_normal(m) * env(m, .004) * .5 + np.sin(2*np.pi*2400*np.arange(m)/SR) * env(m, .006) * .3
def notif():
    m = int(.16 * SR); x = np.arange(m) / SR
    s = np.sin(2*np.pi*1318*x) * env(m, .05)
    s2 = np.zeros(int(.3 * SR)); s2[:m] += s; s2[int(.11*SR):int(.11*SR)+m] += np.sin(2*np.pi*1760*x) * env(m, .07)
    return s2 * .35
def glitch():
    m = int(.22 * SR); s = rng.standard_normal(m)
    s = np.repeat(s[::40], 40)[:m] * (np.sign(np.sin(2*np.pi*31*np.arange(m)/SR)) * .5 + .5)
    return s * env(m, .09) * .28
def key():
    m = int(.025 * SR); return rng.standard_normal(m) * env(m, .003) * rng.uniform(.15, .3)
def put(sig, t):
    i = int(t * SR)
    if i >= len(a): return
    s = sig[:len(a) - i]
    for c in range(ch): a[i:i+len(s), c] += s
for part in spec.split(';'):
    if not part: continue
    k, v = part.split(':')
    if k == 'type':
        t0, t1 = map(float, v.split('-')); t = t0
        while t < t1: put(key(), t); t += rng.uniform(.06, .14)
        continue
    for t in map(float, v.split(',')): put({'click': click, 'notif': notif, 'glitch': glitch}[k](), t)
a = np.clip(a, -1, 1)
o = wave.open(out, 'wb'); o.setnchannels(ch); o.setsampwidth(2); o.setframerate(SR)
o.writeframes((a * 32767).astype(np.int16).tobytes()); o.close()
print(out)
