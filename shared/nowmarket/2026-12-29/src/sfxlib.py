"""مؤثرات صوت ناو ماركت (بوينغ، كاش رجستر، فقاعة، سكراتش، ووش) وخلطها فوق موسيقى make_music.
usage: python3 sfx.py MUSIC.wav OUT.wav "pop@0.0,boing@2.1,cash@4.0,scratch@6,bubble@7,whoosh@8"
"""
import sys, wave, numpy as np
SR = 44100
rng = np.random.default_rng(7)
def env(n, a=0.003, d=0.1):
    x = np.arange(n) / SR; return np.minimum(x / a, 1) * np.exp(-x / d)
def boing():
    n = int(0.6 * SR); x = np.arange(n) / SR
    f = 180 + 260 * np.exp(-x / 0.25) * (1 + 0.35 * np.sin(2 * np.pi * 14 * x))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.22) * 0.55
def bubble():
    n = int(0.12 * SR); x = np.arange(n) / SR
    f = 500 + 1400 * (x / 0.12) ** 0.7
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.04) * 0.5
def pop():
    n = int(0.08 * SR); x = np.arange(n) / SR
    f = 900 * np.exp(-x / 0.02) + 200
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.025) * 0.6
def cash():
    n = int(0.9 * SR); x = np.arange(n) / SR; s = np.zeros(n)
    # كليك الدرج + جرس
    k = int(0.04 * SR); s[:k] += rng.standard_normal(k) * env(k, 0.001, 0.008) * 0.5
    for f, g in [(2093, .35), (2637, .3), (3136, .22), (4186, .12)]:
        st = int(0.06 * SR); m = n - st; xx = np.arange(m) / SR
        s[st:] += np.sin(2 * np.pi * f * xx) * np.exp(-xx / 0.35) * g
    return s * 0.6
def scratch():
    n = int(0.45 * SR); x = np.arange(n) / SR
    nz = rng.standard_normal(n); nz = np.convolve(nz, np.ones(5) / 5, 'same')
    sweep = np.sin(2 * np.pi * np.cumsum(300 + 900 * np.abs(np.sin(2 * np.pi * 3.2 * x))) / SR)
    return (nz * 0.5 + sweep * 0.5) * np.abs(np.sin(2 * np.pi * 3.2 * x)) * np.exp(-x / 0.3) * 0.5
def whoosh():
    n = int(0.4 * SR); x = np.arange(n) / SR
    nz = rng.standard_normal(n); out = np.zeros(n); a = 0.0
    for i in range(n):
        c = 0.02 + 0.25 * (i / n); a += c * (nz[i] - a); out[i] = a
    return out * np.sin(np.pi * x / 0.4) * 0.9
def ding():
    n = int(0.5 * SR); x = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1568 * x) + 0.5 * np.sin(2 * np.pi * 2349 * x)) * env(n, 0.002, 0.15) * 0.3
def hit():
    n = int(0.35 * SR); x = np.arange(n) / SR
    f = 55 + 120 * np.exp(-x / 0.03)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.12)
    k = int(0.02 * SR); click = np.zeros(n); click[:k] = rng.standard_normal(k) * env(k, 0.0005, 0.004) * 0.6
    return (body * 0.95 + click)
FX = dict(boing=boing, bubble=bubble, pop=pop, cash=cash, scratch=scratch, whoosh=whoosh, ding=ding, hit=hit)
def busy():
    # نغمة «مشغول»: 3 طقطقات 480+620Hz
    n = int(0.75 * SR); x = np.arange(n) / SR; s = np.zeros(n)
    for k in range(3):
        st = int(k * 0.25 * SR); m = int(0.16 * SR); xx = np.arange(m) / SR
        g = np.minimum(xx / 0.005, 1) * np.minimum((0.16 - xx) / 0.005, 1)
        s[st:st + m] += (np.sin(2 * np.pi * 480 * xx) + np.sin(2 * np.pi * 620 * xx)) * 0.28 * g
    return s
def ring():
    n = int(0.5 * SR); x = np.arange(n) / SR
    return (np.sin(2 * np.pi * 440 * x) + np.sin(2 * np.pi * 480 * x)) * 0.25 * np.minimum(x / 0.01, 1) * np.exp(-x / 0.4)
FX.update(busy=busy, ring=ring)
