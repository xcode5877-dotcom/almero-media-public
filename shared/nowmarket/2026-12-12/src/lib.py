import os, json, math, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
W, H, FPS = 1080, 1920, 30
BASE = os.path.dirname(os.path.abspath(__file__))
TEAL = (6, 108, 113); TEAL_D = (3, 78, 84); MINT = (61, 223, 208); MINT_BOX = (20, 196, 182)
CREAM = (242, 238, 226); WHITE = (255, 255, 255); INK = (0, 98, 107)
_fc = {}
def F(size, w=900):
    k = (size, w)
    if k not in _fc: _fc[k] = ImageFont.truetype(f'/root/.fonts/Cairo-{w}.ttf', size)
    return _fc[k]
_ic = {}
def img(path):
    if path not in _ic: _ic[path] = Image.open(os.path.join(BASE, path)).convert('RGBA')
    return _ic[path]
def cover(im, w, h, scale=1.0, fx=0.5, fy=0.5):
    iw, ih = im.size; s = max(w / iw, h / ih) * scale
    r = im.resize((max(1, int(iw * s)), max(1, int(ih * s))), Image.LANCZOS)
    x = int((r.width - w) * fx); y = int((r.height - h) * fy)
    return r.crop((x, y, x + w, y + h))
def ease_out(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def back_out(t, s=1.9):
    t = max(0, min(1, t)) - 1; return t * t * ((s + 1) * t + s) + 1
def punch(t, dur=0.28, amt=0.14):
    """zoom punch: big -> 1.0"""
    if t < 0: return 1 + amt
    return 1 + amt * (1 - ease_out(t / dur))
def tsize(text, f):
    b = ImageDraw.Draw(Image.new('L', (1, 1))).textbbox((0, 0), text, font=f, direction='rtl', anchor='ls')
    return b[2] - b[0], b
def text_c(d, cx, y, text, f, fill=WHITE, stroke=0, sfill=None):
    """centered text, y = baseline"""
    w, b = tsize(text, f)
    d.text((cx - w / 2 - b[0], y), text, font=f, fill=fill, direction='rtl', anchor='ls', stroke_width=stroke, stroke_fill=sfill)
def text_r(d, rx, y, text, f, fill=WHITE):
    w, b = tsize(text, f); d.text((rx - w - b[0], y), text, font=f, fill=fill, direction='rtl', anchor='ls')
def box_text(base, cx, y, text, f, bg=MINT_BOX, fg=WHITE, pad=(34, 16), scale=1.0, radius=22, rot=0):
    """text inside rounded box; y = box center. scale for pop-in"""
    if scale <= 0.01: return
    w, b = tsize(text, f); asc, desc = f.getmetrics()
    bw, bh = int(w + pad[0] * 2), int(asc * 0.95 + pad[1] * 2)
    layer = Image.new('RGBA', (bw + 20, bh + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    d.rounded_rectangle((10, 10, 10 + bw, 10 + bh), radius, fill=bg)
    d.text((10 + pad[0] - b[0], 10 + pad[1] + asc * 0.80), text, font=f, fill=fg, direction='rtl', anchor='ls')
    if rot: layer = layer.rotate(rot, Image.BICUBIC, expand=True)
    if scale != 1.0:
        layer = layer.resize((max(1, int(layer.width * scale)), max(1, int(layer.height * scale))), Image.BICUBIC)
    base.alpha_composite(layer, (int(cx - layer.width / 2), int(y - layer.height / 2)))
def pop_scale(t, dur=0.22):
    if t < 0: return 0
    return back_out(t / dur)
def shade(base, y0, y1, alpha=200, up=False):
    g = Image.new('L', (1, 256))
    for i in range(256): g.putpixel((0, i), int(alpha * (i / 255) ** 1.4))
    if up: g = g.transpose(Image.FLIP_TOP_BOTTOM)
    g = g.resize((W, y1 - y0)); blk = Image.new('RGBA', (W, y1 - y0), (2, 40, 44, 255)); blk.putalpha(g)
    base.alpha_composite(blk, (0, y0))
def icon(base):
    ic = img('icon.png').resize((96, 96), Image.LANCZOS); base.alpha_composite(ic, (W - 96 - 48, 250))
def round_logo(path, size):
    im = img(path).copy(); im = ImageOps.fit(im.convert('RGBA'), (size, size), Image.LANCZOS)
    m = Image.new('L', (size, size), 0); ImageDraw.Draw(m).ellipse((0, 0, size - 1, size - 1), fill=255)
    out = Image.new('RGBA', (size + 8, size + 8), (0, 0, 0, 0)); ImageDraw.Draw(out).ellipse((0, 0, size + 7, size + 7), fill=WHITE)
    bg = Image.new('RGBA', (size, size), WHITE); bg.alpha_composite(im); bg.putalpha(m); out.alpha_composite(bg, (4, 4)); return out
def end_card(base, t):
    """t: seconds since end card start (2.6s). teal + mint box"""
    d = ImageDraw.Draw(base)
    # radial-ish teal
    base.paste(Image.new('RGBA', (W, H), TEAL_D), (0, 0))
    glow = Image.new('L', (W, H), 0); ImageDraw.Draw(glow).ellipse((-300, 300, W + 300, H - 200), fill=255)
    glow = glow.filter(ImageFilter.GaussianBlur(220)); base.paste(Image.new('RGBA', (W, H), (9, 126, 133, 255)), (0, 0), glow)
    s = pop_scale(t, 0.3)
    lg = img('logo-light.png'); sz = int(260 * max(0.01, s)); lw = int(lg.width * sz / lg.height)
    if sz > 2: base.alpha_composite(lg.resize((lw, sz), Image.LANCZOS), (W // 2 - lw // 2, 430 + (260 - sz) // 2))
    d = ImageDraw.Draw(base)
    if t > 0.15: text_c(d, W / 2, 870, 'NOW Market', F(96))
    box_text(base, W / 2, 1010, 'نزّل واطلب هسا', F(80), bg=MINT, fg=TEAL_D, scale=pop_scale(t - 0.35))
    if t > 0.6:
        text_c(d, W / 2, 1200, 'توصيل 15 شيكل بدبورية', F(66), fill=WHITE)
        text_c(d, W / 2, 1275, 'ومنوصّل كمان للقرى المجاورة', F(48, 700), fill=CREAM)
    if t > 0.85:
        text_c(d, W / 2, 1420, 'Google Play  ·  App Store', F(44, 700), fill=CREAM)
        box_text(base, W / 2, 1540, 'الرابط بالبايو', F(50), bg=WHITE, fg=TEAL_D, scale=pop_scale(t - 0.85))
def render(name, dur, draw, sfx_events, outdir):
    os.makedirs(outdir, exist_ok=True); n = int(dur * FPS)
    vid = os.path.join(outdir, name + '_v.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', vid], stdin=subprocess.PIPE)
    frames = {}
    for i in range(n):
        t = i / FPS; base = Image.new('RGBA', (W, H), TEAL_D); draw(base, t)
        rgb = base.convert('RGB'); p.stdin.write(rgb.tobytes())
        frames[i] = None
        if i % FPS == 0 and i % (2 * FPS) == 0: rgb.save(os.path.join(outdir, f'{name}_f{i // FPS:02d}.jpg'), quality=80)
    p.stdin.close(); p.wait()
    # sfx track
    import numpy as np, wave
    SR = 44100; N = int(dur * SR) + SR
    import importlib.util
    spec = importlib.util.spec_from_file_location('sfxlib', os.path.join(BASE, 'sfxlib.py')); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    fx = np.zeros(N)
    for nm, at in sfx_events:
        s = m.FX[nm](); i0 = int(at * SR); s = s[:max(0, N - i0)]; fx[i0:i0 + len(s)] += s
    fx = fx[:int(dur * SR)]; pk = np.max(np.abs(fx)) or 1; fx = fx / pk * 0.89
    a = (np.stack([fx, fx], 1) * 32767).astype(np.int16)
    wav = os.path.join(outdir, name + '_sfx.wav'); w = wave.open(wav, 'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes()); w.close()
    out = os.path.join(outdir, name + '.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', wav, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)
    os.remove(vid); return out
