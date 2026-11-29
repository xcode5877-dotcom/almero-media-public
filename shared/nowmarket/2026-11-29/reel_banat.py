# ريل 5/12 «فاتورة سهرتك 3: قعدة البنات» (موشن، بدون تصوير، بدون أسعار أصناف)
import sys; from nm import *
OUT = sys.argv[1]; DUR = 17.3
L = [('شاي', '3 أباريق'), ('«بس لقمة»', '5 مرات'), ('صورة جماعية', '37 محاولة'), ('حكي عن الشغل', 'ساعتين'), ('«مش جوعانة»', 'قالتها وأكلت'), ('الثلاجة', 'فاضية')]
T1, ST = 2.6, 1.3
LT = [T1 + i * ST for i in range(len(L))]          # 2.6 … 9.1
TOT = LT[-1] + 1.4                                    # 10.5
STP = TOT + 1.2                                       # 11.7
FZ = STP + 1.2                                        # 12.9
EN = FZ + 1.4                                         # 14.3
PX, PW, PY = 130, 820, 470
def paper(h):
    p = Image.new('RGBA', (PW + 40, h + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    sh = Image.new('RGBA', p.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((20, 28, PW + 20, h + 28), fill=(0, 0, 0, 80))
    p.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    d.rectangle((20, 20, PW + 20, h + 20), fill='#FFFDF6')
    z = 22  # حافة مسنّنة تحت
    pts = [(20, h + 20)] + [(20 + i * z + z / 2, h + 20 + (z * 0.6 if i % 2 == 0 else 0)) for i in range(PW // z + 1)] + [(PW + 20, h + 20)]
    d.polygon(pts + [(PW + 20, h + 10), (20, h + 10)], fill='#FFFDF6')
    return p
def scene(t):
    im = bg(); d = ImageDraw.Draw(im); icon(im)
    n = sum(1 for a in LT if t >= a)
    h = 230 + n * 118 + (190 if t >= TOT else 0)
    grow = 0
    if n and t < LT[n - 1] + 0.25: grow = (1 - ease((t - LT[n - 1]) / 0.25)) * 118
    p = paper(int(h - grow)); pd = ImageDraw.Draw(p)
    cx = PW / 2 + 20
    txt(pd, (cx, 95), 'فاتورة سهرتك #3', 64, TD)
    txt(pd, (cx, 170), 'قعدة البنات · السبت بالليل', 40, TS, 'Bold')
    for x in range(50, PW, 28): pd.line((x, 225, x + 14, 225), fill='#9DB9BA', width=3)
    for i in range(n):
        y = 290 + i * 118; a, b = L[i]
        k = ease((t - LT[i]) / 0.25)
        txt(pd, (PW - 30, y), a, 54, '#1B1B1B', 'ExtraBold', 'rm')
        col = '#E2574C' if b == 'فاضية' else TD
        txt(pd, (70 - (1 - k) * 60, y), b, 50, col, 'Black', 'lm')
    if t >= TOT:
        y = 290 + n * 118 + 30
        for x in range(50, PW, 28): pd.line((x, y - 50, x + 14, y - 50), fill='#9DB9BA', width=3)
        txt(pd, (PW - 30, y + 10), 'المجموع:', 50, TS, 'Black', 'rm')
        hl_word(pd, 320, y + 10, 'سهرة ما بتنتسى', 54, pad=22)
    im.alpha_composite(p, (PX - 20, PY))
    # الهوك فوق الفاتورة بالأول
    if t < T1:
        k = back((t + 0.15) / 0.35)
        hk = Image.new('RGBA', (W, 260), (0, 0, 0, 0)); hd = ImageDraw.Draw(hk)
        txt(hd, (W / 2, 70), 'قعدة البنات بلّشت…', 90, '#FFFFFF')
        paste(im, hk, W / 2, 1150, 0.6 + 0.4 * k)
        paste(im, sticker('والثلاجة فاضية', 70, MINT, DARK, -5), W / 2, 1330, back((t - 0.4) / 0.35))
    if t >= STP:
        k = back((t - STP) / 0.35)
        s = Image.new('RGBA', (900, 230), (0, 0, 0, 0)); sd = ImageDraw.Draw(s)
        sd.rounded_rectangle((10, 10, 890, 220), 34, fill='#FFFFFF', outline=HL, width=12)
        txt(sd, (450, 80), 'والحل؟ اطلبي من البيت', 60, HL)
        txt(sd, (450, 160), 'توصيل 15 شيكل بدبورية', 52, TD)
        s = s.rotate(-5, expand=True, resample=Image.BICUBIC)
        paste(im, s, W / 2, 1180, 1.6 - 0.6 * k, min(1, k + 0.2))
    return im
def frame(t):
    if t >= EN: return end_frame(scene(EN - 0.01), t - EN, 'السهرة عليكم، والتوصيل علينا')
    im = scene(min(t, FZ))
    if t >= FZ:
        im = freeze(im); dx, dy = shake(t, FZ, 0.35, 16)
        paste(im, sticker('منشني شلّتك', 76, MINT, DARK, 6), W / 2 + dx, 380 + dy + 0, back((t - FZ) / 0.3))
    return punch(im, t, [0] + LT + [TOT, STP, FZ])
render(frame, OUT, DUR, sys.argv)
