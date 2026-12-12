import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from lib import *
# «تالت مرة برنّ… ولسا مشغول» — أسعار كتالوج التطبيق 12/12/2026
CARDS = [  # img, logo, shop, dish, price
    ('img/a_sushi.webp', 'logos/fee-sushi.img', 'FEE SUSHI', 'رول كرانشي', 48),
    ('img/a_shawarma.webp', 'logos/steek.img', 'סטייק על הדרך', 'بيتا شاورما', 42),
    ('img/a_burger.webp', 'logos/burger-bar.img', 'burger bar', 'برجر كريسبي', 53),
    ('img/a_noodles.webp', None, 'من هون وهون', 'نودلز وشرمس', 37),
]
CALLS = [0.0, 0.85, 1.7]
TFRZ = 2.5          # freeze "ولسا مشغول"
TSTOP = 3.5         # بطّل تتصل
TC = 4.6            # cards start
CD = 1.45
TF = TC + CD * len(CARDS)   # 15 payoff
TE = TF + 2.2
DUR = TE + 2.6
HEB = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/opensans/OpenSans[wdth,wght].ttf', 46)
try: HEB.set_variation_by_name('Bold')
except Exception: pass
def call_screen(base, t):
    bg = cover(img('img/a_shawarma.webp'), W, H, scale=1.15).filter(ImageFilter.GaussianBlur(28))
    base.alpha_composite(bg); base.alpha_composite(Image.new('RGBA', (W, H), (2, 52, 58, 205)))
    k = sum(1 for c in CALLS if t >= c); lc = t - CALLS[k - 1]
    shake = int(14 * math.sin(lc * 70) * max(0, 1 - lc / 0.25)) if t < TFRZ else 0
    zs = punch(t - TFRZ, 0.3, 0.25) if t >= TFRZ else punch(lc, 0.22, 0.06)
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    text_c(d, W / 2, 610, 'المطعم', F(110))
    text_c(d, W / 2, 700, 'جاري الاتصال…' if (t % 0.85) < 0.4 and t < TFRZ else '', F(46, 700), fill=CREAM)
    # avatar
    d.ellipse((W / 2 - 150, 760, W / 2 + 150, 1060), fill=(9, 126, 133)); text_c(d, W / 2, 965, 'م', F(170), fill=WHITE)
    # status
    ph = (lc % 0.5) < 0.3
    box_text(layer, W / 2, 1180, 'مشغول', F(84), bg=WHITE, fg=TEAL_D, scale=1.0 if ph or t >= TFRZ else 0.96)
    text_c(d, W / 2, 1320, f'محاولة {k}', F(60, 700), fill=MINT)
    # buttons
    if t < TFRZ:
        d.ellipse((W / 2 - 75, 1500, W / 2 + 75, 1650), fill=WHITE)
        d.rounded_rectangle((W / 2 - 40, 1565, W / 2 + 40, 1590), 10, fill=TEAL)
    if zs != 1:
        layer = layer.resize((int(W * zs), int(H * zs)), Image.BICUBIC)
        layer = layer.crop(((layer.width - W) // 2, (layer.height - H) // 2, (layer.width - W) // 2 + W, (layer.height - H) // 2 + H))
    base.alpha_composite(layer, (shake, 0))
    box_text(base, W / 2, 400, 'تالت مرة برنّ…', F(88), bg=MINT_BOX, scale=pop_scale(t, 0.18))
    if t >= TFRZ:
        base.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(120 * max(0, 1 - (t - TFRZ) / 0.12)))))
        box_text(base, W / 2, 1530, 'ولسا مشغول!', F(110), bg=MINT, fg=TEAL_D, scale=punch(t - TFRZ, 0.22, 0.5), rot=-5)
def stop_screen(base, t):
    lt = t - TSTOP
    base.paste(Image.new('RGBA', (W, H), TEAL), (0, 0))
    d = ImageDraw.Draw(base)
    s = punch(lt, 0.25, 0.45)
    box_text(base, W / 2, 860, 'بطّل تتصل', F(int(150 * s)), bg=WHITE, fg=TEAL_D, rot=-3)
    if lt > 0.45: text_c(d, W / 2, 1100, 'افتح التطبيق واختار', F(76), fill=MINT)
def card(base, t):
    i = min(len(CARDS) - 1, int((t - TC) / CD)); lt = t - TC - i * CD
    im, lg, shop, dish, pr = CARDS[i]
    base.paste(Image.new('RGBA', (W, H), CREAM), (0, 0)); d = ImageDraw.Draw(base)
    # app bar
    d.rectangle((0, 0, W, 210), fill=TEAL); text_c(d, W / 2, 175, 'NOW Market', F(58), fill=WHITE)
    # card slides from right
    sx = int(W * (1 - ease_out(lt / 0.28)))
    cw, chh = 940, 1090
    c = Image.new('RGBA', (cw, chh), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
    cd.rounded_rectangle((0, 0, cw - 1, chh - 1), 44, fill=WHITE)
    ph = cover(img(im), cw, 680, scale=1.0 + 0.05 * lt); m = Image.new('L', (cw, 680), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, cw - 1, 800), 44, fill=255); ph.putalpha(m); c.alpha_composite(ph, (0, 0))
    if lg:
        rl = round_logo(lg, 120); c.alpha_composite(rl, (cw - 40 - rl.width, 620))
        sf = HEB if any('\u0590' <= ch <= '\u05ff' for ch in shop) else F(46, 700)
        text_r(cd, cw - 40 - rl.width - 20, 712, shop, sf, fill=(68, 134, 136))
    else:
        text_r(cd, cw - 50, 730, shop, F(46, 700), fill=(68, 134, 136))
    text_r(cd, cw - 50, 870, dish, F(96), fill=TEAL_D)
    text_r(cd, cw - 50, 1010, f'{pr} شيكل', F(80), fill=TEAL)
    base.alpha_composite(c, ((W - cw) // 2 + sx, 380))
    # add-to-cart pop
    bs = pop_scale(lt - 0.55, 0.2)
    if lt > 0.55:
        box_text(base, W / 2, 1570, '+ للسلة', F(76), bg=TEAL, fg=WHITE, scale=bs * (0.92 if 0.55 < lt < 0.68 else 1.0))
    ImageDraw.Draw(base).text((W / 2, 1700), f'{i + 1}/{len(CARDS)}', font=F(48, 700), fill=(68, 134, 136), anchor='ms')
def payoff(base, t):
    lt = t - TF
    ph = cover(img('img/a_noodles.webp'), W, H, scale=1.1 + 0.03 * lt).filter(ImageFilter.GaussianBlur(8))
    base.alpha_composite(ph); base.alpha_composite(Image.new('RGBA', (W, H), (3, 78, 84, 185)))
    d = ImageDraw.Draw(base)
    box_text(base, W / 2, 620, 'ولا رنّة، ولا انتظار', F(84), bg=WHITE, fg=TEAL_D, scale=pop_scale(lt))
    if lt > 0.4:
        s = punch(lt - 0.4, 0.25, 0.5); text_c(d, W / 2, 1110, '15', F(int(320 * s)), fill=MINT)
        text_c(d, W / 2, 1190, 'شيكل توصيل بدبورية', F(76), fill=WHITE)
    box_text(base, W / 2, 1370, 'أرخص توصيل بالمنطقة', F(70), bg=MINT_BOX, scale=pop_scale(lt - 0.9), rot=-2)
def draw(base, t):
    if t < TSTOP: call_screen(base, t)
    elif t < TC: stop_screen(base, t)
    elif t < TF: card(base, t)
    elif t < TE: payoff(base, t)
    else: end_card(base, t - TE); return
    icon(base)
SFX = [('pop', 0.0)]
for c in CALLS: SFX += [('busy', c), ('hit', c)]
SFX += [('hit', TFRZ), ('scratch', TFRZ + 0.02), ('boing', TFRZ + 0.1), ('whoosh', TSTOP - 0.12), ('hit', TSTOP), ('pop', TSTOP + 0.45)]
for i in range(len(CARDS)):
    a = TC + i * CD; SFX += [('whoosh', a - 0.1), ('hit', a + 0.25), ('bubble', a + 0.55), ('pop', a + 0.58)]
SFX += [('whoosh', TF - 0.1), ('pop', TF), ('hit', TF + 0.4), ('cash', TF + 0.45), ('pop', TF + 0.9)]
SFX += [('whoosh', TE - 0.12), ('hit', TE + 0.05), ('pop', TE + 0.35), ('ding', TE + 0.85)]
if __name__ == '__main__':
    print(render('reel_busy_1412', DUR, draw, SFX, sys.argv[1]), DUR)
