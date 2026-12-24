import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from lib import *
# فاتورة سهرتك — ليلة راس السنة: 5 صحاب، طلبية Matador Burger (فاتح 12:00–00:00). أسعار كتالوج التطبيق 24/12/2026 (displayPrice)
LINES = [  # (img, text, qty, price)  Matador Burger، كتالوج 24/12/2026: برجر 200 = 53، ميكس = 32، حلقات بصل = 21
    ('img/n_burger.webp', 'برجر 200 غرام', '5× · واحد لكل واحد', 265),
    ('img/n_mix.webp', 'ميكس', '2× · للنص', 64),
    ('img/n_rings.webp', 'حلقات بصل', '1× · للي بيسرق', 21),
    (None, 'توصيل لباب البيت', '', 15),
]
TOTAL = 365
PER = 73
T1 = 2.7
LT = [T1 + 0.5, T1 + 1.4, T1 + 2.3, T1 + 3.2]
TT = T1 + 4.3
TS = TT + 1.0
TF = TS + 1.8
TE = TF + 2.3
DUR = TE + 2.6
MUTED = (68, 134, 136)

def clock_str(t):
    return '31.12'
def _unused(t):
    # 19:00 -> 21:30 خلال 0.3..1.5 ث (بيتسا النور فاتح 18:00–23:30)
    p = ease_out((t - 0.3) / 1.2)
    mins = int(19 * 60 + p * 150) % (24 * 60)
    return f'{mins // 60:02d}:{mins % 60:02d}'

def opener(base, t):
    ph = cover(img('img/n_burger.webp'), W, H, scale=1.25 + 0.03 * t).filter(ImageFilter.GaussianBlur(14))
    base.alpha_composite(ph); base.alpha_composite(Image.new('RGBA', (W, H), (3, 60, 66, 200)))
    d = ImageDraw.Draw(base)
    # الساعة: ضربة بأول فريم
    s = punch(t, 0.25, 0.35)
    f = F(int(250 * s)); cs = clock_str(t)
    d.text((W / 2, 760), cs, font=f, fill=MINT if t > 1.5 else WHITE, anchor='ms')
    text_c(d, W / 2, 850, 'آخر ليلة بالسنة', F(56, 700), fill=CREAM)
    box_text(base, W / 2, 1060, 'الصحاب جايين', F(104), bg=WHITE, fg=TEAL_D, scale=pop_scale(t - 0.15), rot=-3)
    if t > 1.55: box_text(base, W / 2, 1230, 'وطلعوا خمسة', F(84), bg=MINT_BOX, scale=pop_scale(t - 1.55), rot=2)
    if t > 2.1: box_text(base, W / 2, 1400, 'خلّينا نشوف الفاتورة', F(58), bg=TEAL, scale=pop_scale(t - 2.1))

def receipt(base, t):
    bg = cover(img('img/n_burger.webp'), W, H).filter(ImageFilter.GaussianBlur(18))
    base.alpha_composite(bg); base.alpha_composite(Image.new('RGBA', (W, H), (3, 78, 84, 170)))
    lt = t - T1; py = int(1920 * (1 - ease_out(lt / 0.35)))
    px0, px1 = 90, W - 90; top = 300 + py; PH = 1240
    paper = Image.new('RGBA', (px1 - px0, PH), (255, 255, 255, 255))
    d = ImageDraw.Draw(paper); pw = paper.width
    for x in range(0, pw, 40): d.polygon([(x, PH), (x + 20, PH - 20), (x + 40, PH)], fill=(0, 0, 0, 0))
    text_c(d, pw / 2, 100, 'فاتورة سهرتك', F(76), fill=TEAL_D)
    rl = round_logo('logos/matador-burger.img', 70); paper.alpha_composite(rl, (pw // 2 + 70, 128))
    text_r(d, pw // 2 + 50, 182, 'Matador · ليلة راس السنة', F(44, 700), fill=MUTED)
    d.line((40, 225, pw - 40, 225), fill=(200, 200, 200), width=3)
    y = 250
    for i, (im, txt, q, pr) in enumerate(LINES):
        ll = t - LT[i]
        if ll < 0: break
        sc = min(1, ll / 0.15); yy = y + int(30 * (1 - sc))
        if im:
            th = cover(img(im), 220, 170); m = Image.new('L', th.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 219, 169), 18, fill=255)
            th.putalpha(m); paper.alpha_composite(th, (pw - 40 - 220, yy))
            text_r(d, pw - 40 - 240, yy + 70, txt, F(50, 900), fill=TEAL_D)
            if q: text_r(d, pw - 40 - 240, yy + 135, q, F(40, 700), fill=MUTED)
            d.text((40, yy + 120), str(pr), font=F(72), fill=TEAL_D, anchor='ls')
            y += 200
        else:
            text_r(d, pw - 40, yy + 75, txt, F(52, 900), fill=TEAL_D)
            d.text((40, yy + 75), str(pr), font=F(72), fill=TEAL_D, anchor='ls')
            y += 110
    if t >= TT:
        d.line((40, y + 10, pw - 40, y + 10), fill=TEAL_D, width=4)
        text_r(d, pw - 40, y + 110, 'المجموع', F(80), fill=TEAL_D)
        d.text((40, y + 110), f'{TOTAL}', font=F(84), fill=TEAL_D, anchor='ls')
    base.alpha_composite(paper, (px0, top))
    if t >= TS:
        box_text(base, W / 2, top + PH + 70, f'يعني {PER} شيكل للواحد', F(66), bg=MINT_BOX, scale=punch(t - TS, 0.22, 0.4), rot=-4)

def payoff(base, t):
    lt = t - TF
    ph = cover(img('img/n_mix.webp'), W, H, scale=1.08 + 0.03 * lt).filter(ImageFilter.GaussianBlur(6))
    base.alpha_composite(ph); base.alpha_composite(Image.new('RGBA', (W, H), (3, 78, 84, 175)))
    d = ImageDraw.Draw(base)
    box_text(base, W / 2, 640, 'والتوصيل؟', F(90), bg=WHITE, fg=TEAL_D, scale=pop_scale(lt))
    s = punch(lt - 0.35, 0.25, 0.5)
    if lt > 0.35:
        text_c(d, W / 2, 1120, '15', F(int(330 * s)), fill=MINT)
        text_c(d, W / 2, 1190, 'شيكل بس بدبورية', F(78), fill=WHITE)
    box_text(base, W / 2, 1370, 'أرخص توصيل بالمنطقة', F(72), bg=MINT_BOX, scale=pop_scale(lt - 0.8), rot=-2)
    if lt > 1.3: text_c(d, W / 2, 1530, 'وإنتو ركّزوا بالعدّ التنازلي', F(58, 700), fill=CREAM)

def draw(base, t):
    if t < T1: opener(base, t)
    elif t < TF: receipt(base, t)
    elif t < TE: payoff(base, t)
    else: end_card(base, t - TE); return
    icon(base)

SFX = [('hit', 0.0), ('whoosh', 0.0), ('scratch', 0.3), ('pop', 0.15), ('ding', 1.5), ('pop', 1.55), ('pop', 2.1), ('whoosh', T1 - 0.1), ('hit', T1 + 0.3)]
for at in LT: SFX += [('bubble', at), ('pop', at + 0.05)]
SFX += [('cash', TT), ('hit', TS), ('boing', TS + 0.05), ('whoosh', TF - 0.1), ('pop', TF), ('hit', TF + 0.35), ('cash', TF + 0.4), ('pop', TF + 0.8), ('pop', TF + 1.3)]
SFX += [('whoosh', TE - 0.12), ('hit', TE + 0.05), ('pop', TE + 0.35), ('ding', TE + 0.85)]
if __name__ == '__main__':
    print(render('reel_nye_3112', DUR, draw, SFX, sys.argv[1]), DUR)
