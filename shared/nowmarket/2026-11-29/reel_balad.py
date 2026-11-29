# ريل 2/12 «كل بلد إلها طلبها… إنت من وين؟» إشعارات طلبات (موشن، بدون تصوير)
import sys; from nm import *
OUT = sys.argv[1]; DUR = 16.8
N = [('دبورية', 'زيدوا صوص… ومع الصوص، صوص'), ('إكسال', 'بدون بصل. لا، مع بصل. لا خلص بدون'),
     ('الشبلي', 'بس إشي خفيف… لـ6 أشخاص'), ('أم الغنم', 'وصّلوا قبل ما يبلّش الماتش'), ('الناعورة', 'إشي حلو، أي إشي، بس الليلة')]
T1, ST = 2.6, 1.85
ARR = [T1 + i * ST for i in range(len(N))]
FZ, EN = ARR[-1] + 1.6, ARR[-1] + 3.4  # 12.6, 14.4
def notif(v, note):
    c = card(900, 210, '#FFFFFF', 44, 70); d = ImageDraw.Draw(c)
    c.alpha_composite(ICON.resize((86, 86), Image.LANCZOS), (900 + 20 - 40 - 86, 46))
    txt(d, (900 + 20 - 150, 82), 'NOW Market · طلب جديد', 34, TS, 'Bold', 'rm')
    txt(d, (70, 82), 'هسا', 32, TS, 'Bold', 'lm')
    w = tw(v, 44) + 40; x1 = 900 + 20 - 40
    d.rounded_rectangle((x1 - w, 140, x1, 196), 26, fill=HL); txt(d, (x1 - w / 2, 165), v, 44, '#FFFFFF')
    q = f'«{note}»'; fs = 40
    while tw(q, fs, 'ExtraBold') > x1 - w - 24 - 50: fs -= 1
    txt(d, (x1 - w - 24, 167), q, fs, TD, 'ExtraBold', 'rm')
    return c
CARDS = [notif(*n) for n in N]
STK = sticker('وإنت؟ اكتب بلدك بالكومنت', 62, MINT, DARK, -6)
HOOK = sticker('إنت من وين؟', 66, MINT, DARK, 5)
def scene(t):
    im = bg(); d = ImageDraw.Draw(im); icon(im)
    # العنوان ثابت فوق
    k = back(t / 0.35)
    title = Image.new('RGBA', (W, 200), (0, 0, 0, 0)); td = ImageDraw.Draw(title)
    txt(td, (W / 2, 100), 'كل بلد إلها طلبها…', 92, '#FFFFFF')
    paste(im, title, W / 2, 520, 0.6 + 0.4 * k)
    paste(im, HOOK, W / 2, 680, back((t - 0.3) / 0.35))
    # الإشعارات: الأحدث فوق، والقديمة بتنزل
    shown = [i for i, a in enumerate(ARR) if t >= a - 0.25]
    if t < T1 - 0.25:  # من أول فريم: إشعار تجريبي بينزل
        kk = back(t / 0.45); paste(im, CARDS[0], W / 2, 850, 0.7 + 0.3 * kk, min(1, 0.3 + kk))
        dot = (math.sin(t * 8) + 1) / 2
        txt(d, (W / 2, 1150), 'الليلة الطلبات وصلت من كل البلاد…', 50, (255, 255, 255, int(150 + 100 * dot)), 'Bold')
        return im
    for rank, i in enumerate(reversed(shown)):
        if rank > 3: break
        a = ARR[i]; kk = ease((t - a + 0.25) / 0.35)
        y = 850 + rank * 235
        if rank == 0: y = 850 - (1 - kk) * 160
        else:
            prev = ease((t - ARR[shown[-1]] + 0.25) / 0.35); y = 850 + (rank - 1 + prev) * 235
        paste(im, CARDS[i], W / 2, y, 1, kk if rank == 0 else max(0.35, 1 - rank * 0.12))
    return im
def frame(t):
    if t >= EN: return end_frame(scene(EN - 0.01) if t < EN + 0.4 else Image.new('RGBA', (W, H)), t - EN, 'من أي بلد، الطلب بيوصلك')
    im = scene(min(t, FZ))
    if t >= FZ:
        im = freeze(im); k = back((t - FZ) / 0.35); dx, dy = shake(t, FZ + 0.3)
        paste(im, STK, W / 2 + dx, 690 + dy, 1.1 * k)
    return punch(im, t, [0] + ARR + [FZ])
render(frame, OUT, DUR, sys.argv)
print(ARR, FZ, EN)
