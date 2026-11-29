# مكتبة ريلز ناو ماركت (هوية nowmarket بس: تيل/منت/كريمي، zoom punch، ستيكرز، فريز فريم)
import subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
FONT = '/tmp/claude-0/-home-claude/2025cc2a-28d1-52e8-993b-4111ae41169d/scratchpad/fonts/Cairo.ttf'
W, H, FPS = 1080, 1920, 30
TEAL, DARK, MID, MINT, HL, CREAM, TD, TS = '#066C71', '#034E54', '#097E85', '#3DDFD0', '#14C4B6', '#F2EEE2', '#00626B', '#448688'
ICON = Image.open('/home/claude/nmd-hub/brand/nowmarket/icon.png').convert('RGBA')
_fc = {}
def F(size, w='Black'):
    k = (size, w)
    if k not in _fc:
        f = ImageFont.truetype(FONT, size); f.set_variation_by_name(w); _fc[k] = f
    return _fc[k]
def txt(d, xy, s, size, fill, w='Black', anchor='mm'):
    d.text(xy, s, font=F(size, w), fill=fill, anchor=anchor, direction='rtl', language='ar')
def tw(s, size, w='Black'):
    b = F(size, w).getbbox(s, direction='rtl', language='ar'); return b[2] - b[0]
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def back(x):
    x = max(0, min(1, x)); c = 1.9
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
_g = Image.radial_gradient('L').resize((W * 2, H * 2)).crop((W // 2, H // 2, W // 2 + W, H // 2 + H))
BG = Image.composite(Image.new('RGB', (W, H), DARK), Image.new('RGB', (W, H), MID), _g).convert('RGBA')
def bg(): return BG.copy()
def icon(im, t_hide=None):
    im.alpha_composite(ICON.resize((110, 110), Image.LANCZOS), (W - 190, 250))
def paste(base, layer, cx, cy, s=1.0, alpha=1.0, rot=0):
    if s <= 0.01: return
    l = layer
    if rot: l = l.rotate(rot, expand=True, resample=Image.BICUBIC)
    if s != 1: l = l.resize((max(1, int(l.width * s)), max(1, int(l.height * s))), Image.LANCZOS)
    if alpha < 1:
        l = l.copy(); a = l.split()[3].point(lambda v: int(v * alpha)); l.putalpha(a)
    base.alpha_composite(l, (int(cx - l.width / 2), int(cy - l.height / 2)))
def card(wd, ht, fill, radius=40, shadow=90):
    c = Image.new('RGBA', (wd + 40, ht + 40), (0, 0, 0, 0))
    sh = Image.new('RGBA', c.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((20, 28, wd + 20, ht + 28), radius, fill=(0, 0, 0, shadow))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    ImageDraw.Draw(c).rounded_rectangle((20, 20, wd + 20, ht + 20), radius, fill=fill)
    return c
def hl_word(d, cx, cy, s, size, fill='#FFFFFF', box=HL, pad=26):
    w = tw(s, size); d.rounded_rectangle((cx - w / 2 - pad, cy - size * 0.62, cx + w / 2 + pad, cy + size * 0.62), 22, fill=box)
    txt(d, (cx, cy - size * 0.06), s, size, fill)
def sticker(s, size=54, fill=MINT, color=DARK, rot=-7):
    w = tw(s, size) + 70; h = int(size * 1.7)
    c = Image.new('RGBA', (w + 30, h + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((15, 15, w + 15, h + 15), h // 2, fill='#FFFFFF')
    d.rounded_rectangle((23, 23, w + 7, h + 7), h // 2 - 8, fill=fill)
    txt(d, ((w + 30) / 2, (h + 30) / 2 - size * 0.05), s, size, color)
    return c.rotate(rot, expand=True, resample=Image.BICUBIC)
def punch(im, t, cuts, amt=0.12, dur=0.22):
    """zoom punch: بكل كت الشاشة بتنضرب لقدّام وبترجع"""
    k = 0
    for c in cuts:
        if c <= t < c + dur: k = 1 - ease((t - c) / dur)
    if k <= 0: return im
    s = 1 + amt * k; l = im.resize((int(W * s), int(H * s)), Image.BILINEAR)
    x = (l.width - W) // 2; y = (l.height - H) // 2
    return l.crop((x, y, x + W, y + H))
def shake(t, t0, dur=0.3, amp=14):
    if not (t0 <= t < t0 + dur): return 0, 0
    k = 1 - (t - t0) / dur; return int(amp * k * math.sin(t * 90)), int(amp * k * math.cos(t * 70))
def freeze(im, label='⏸'):
    g = ImageEnhance.Color(im.convert('RGB')).enhance(0.25).convert('RGBA')
    return g
def end_card(line1='خليك بالبيت'):
    e = Image.new('RGBA', (W, H), CREAM); d = ImageDraw.Draw(e)
    e.alpha_composite(ICON.resize((300, 300), Image.LANCZOS), (W // 2 - 150, 380))
    txt(d, (W / 2, 790), line1, 70, TS, 'Bold')
    txt(d, (W / 2, 900), 'نزّل NOW Market', 104, TD)
    d.rounded_rectangle((W / 2 - 300, 1000, W / 2 + 300, 1120), 60, fill=TD); txt(d, (W / 2, 1056), 'الرابط بالبايو', 60, '#FFFFFF')
    txt(d, (W / 2, 1230), 'توصيل 15 شيكل بدبورية', 56, TD, 'ExtraBold')
    txt(d, (W / 2, 1305), 'ومنوصّل كمان للقرى المجاورة', 44, TS, 'Bold')
    for i, s in enumerate(['App Store', 'Google Play']):
        x = W / 2 - 240 + i * 480
        d.rounded_rectangle((x - 200, 1400, x + 200, 1500), 24, fill='#111111'); d.text((x, 1450), s, font=F(46, 'Bold'), fill='#FFFFFF', anchor='mm')
    return e
END_CACHE = {}
def end_frame(im, lt, line1='خليك بالبيت'):
    if line1 not in END_CACHE: END_CACHE[line1] = end_card(line1)
    e = END_CACHE[line1]; k = ease(lt / 0.4)
    if k >= 1: return e.copy()
    mask = Image.new('L', (W, H), 0); ImageDraw.Draw(mask).ellipse((W / 2 - 1300 * k, H / 2 - 1300 * k, W / 2 + 1300 * k, H / 2 + 1300 * k), fill=255)
    im = im.copy(); im.paste(e, (0, 0), mask); return im
def render(frame, out, dur, argv):
    if len(argv) > 2:
        for tt in argv[2].split(','):
            frame(float(tt)).convert('RGB').save(out.replace('.mp4', f'_f{tt}.jpg'), quality=85)
        return
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)):
        p.stdin.write(frame(i / FPS).convert('RGB').tobytes())
    p.stdin.close(); p.wait()
