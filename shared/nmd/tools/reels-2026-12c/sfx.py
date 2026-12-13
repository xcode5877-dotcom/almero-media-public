"""مؤثرات NMD بدون موسيقى (قرار 1/12: make_music ممنوع؛ الموسيقى من مكتبة إنستغرام وقت الجدولة).
whoosh وضربة بكل انتقال، «بوب» للنصوص، وبصمة NMD: glitch، كليك، نوتيفيكيشن، كيبورد. كله مولّد بالكود.
usage: python3 sfx.py out.wav DUR "whoosh:3.5,8;hit:3.6;pop:1,2;glitch:0;click:20;notif:12;type:8-10"
"""
import sys, wave, numpy as np
SR = 44100
out, dur, spec = sys.argv[1], float(sys.argv[2]), sys.argv[3]
a = np.zeros((int(dur * SR), 2))
rng = np.random.default_rng(13)
def env(m, d): x = np.arange(m) / SR; return np.exp(-x / d)
def click():
    m = int(.03 * SR); return rng.standard_normal(m) * env(m, .004) * .5 + np.sin(2*np.pi*2400*np.arange(m)/SR) * env(m, .006) * .3
def notif():
    m = int(.16 * SR); x = np.arange(m) / SR
    s2 = np.zeros(int(.3 * SR)); s2[:m] += np.sin(2*np.pi*1318*x) * env(m, .05)
    s2[int(.11*SR):int(.11*SR)+m] += np.sin(2*np.pi*1760*x) * env(m, .07); return s2 * .35
def glitch():
    m = int(.22 * SR); s = rng.standard_normal(m)
    s = np.repeat(s[::40], 40)[:m] * (np.sign(np.sin(2*np.pi*31*np.arange(m)/SR)) * .5 + .5); return s * env(m, .09) * .3
def key():
    m = int(.025 * SR); return rng.standard_normal(m) * env(m, .003) * rng.uniform(.15, .3)
def whoosh():
    m = int(.45 * SR); n = rng.standard_normal(m); x = np.arange(m) / m
    # فلتر بسيط متحرك: متوسط متحرك بطول متغير
    out = np.zeros(m); acc = 0
    for i in range(m):
        k = .02 + .5 * x[i]; acc = acc * (1 - k) + n[i] * k; out[i] = acc
    shape = np.sin(np.pi * x) ** 2
    return out * shape * .55
def hit():
    m = int(.35 * SR); x = np.arange(m) / SR
    f = 120 * np.exp(-x * 18) + 45
    s = np.sin(2*np.pi*np.cumsum(f)/SR) * env(m, .12)
    s[:int(.01*SR)] += rng.standard_normal(int(.01*SR)) * .4
    return s * .7
def pop():
    m = int(.07 * SR); x = np.arange(m) / SR
    f = 900 * np.exp(-x * 40) + 300
    return np.sin(2*np.pi*np.cumsum(f)/SR) * env(m, .02) * .35
F = {'click': click, 'notif': notif, 'glitch': glitch, 'whoosh': whoosh, 'hit': hit, 'pop': pop}
def put(sig, t, pan=0):
    i = int(t * SR)
    if i >= len(a) or i < 0: return
    s = sig[:len(a) - i]
    a[i:i+len(s), 0] += s * (1 - pan); a[i:i+len(s), 1] += s * (1 + pan)
for part in spec.split(';'):
    if not part: continue
    k, v = part.split(':')
    if k == 'type':
        for rg in v.split(','):
            t0, t1 = map(float, rg.split('-')); t = t0
            while t < t1: put(key(), t); t += rng.uniform(.06, .14)
        continue
    for t in map(float, v.split(',')):
        off = -.3 if k == 'whoosh' else 0  # الwhoosh بيبلّش قبل القطع
        put(F[k](), t + off, rng.uniform(-.3, .3))
a = a / max(1, np.abs(a).max() / .89)
o = wave.open(out, 'wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR)
o.writeframes((a * 32767).astype(np.int16).tobytes()); o.close(); print(out)
