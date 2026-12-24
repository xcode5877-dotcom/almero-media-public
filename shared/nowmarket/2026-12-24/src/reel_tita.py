import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from lib import *
# «تيتا: ولك يمّا، مين بيوصل لأم الغنم؟» — شات، أسعار كتالوج التطبيق 12/12/2026
GREY = (255, 255, 255); ME = (214, 246, 240); MUTED = (68, 134, 136)
MSGS = [  # (t, who, kind, payload)
    (1.2, 'her', 'txt', 'ولك يمّا، مين بيوصل لأم الغنم؟'),
    (2.5, 'me', 'txt', 'NOW Market يا ستّي'),
    (3.7, 'her', 'txt', 'وشو عندهم؟'),
    (4.7, 'me', 'food', ('img/t_sandwich.webp', 'جابيتا صدر دجاج', 'ساندويش', 32)),
    (5.8, 'me', 'food', ('img/b_kabab.webp', 'وجبة سياخ كباب', 'مشاوي ابو الجبر', 63)),
    (6.9, 'me', 'food', ('img/b_cheese.webp', 'أربع أجبان', 'مخبز القريه', 17)),
    (8.0, 'me', 'food', ('img/t_omali.webp', 'أم علي', 'blue bar', 32)),
    (9.2, 'her', 'txt', 'اطلبلي الأجبان والأم علي'),
    (10.2, 'me', 'txt', 'تم يا ستّي، الطلب بالطريق'),
    (11.3, 'her', 'txt', 'الله يرضى عليك يمّا'),
]
TSTAMP = 12.1
TF = 13.6
TE = TF + 2.4
DUR = TE + 2.6
TOPBAR = 330; BOTTOM = 1600
def bubble_img(who, kind, payload):
    bg = ME if who == 'me' else GREY
    if kind == 'txt':
        f = F(58, 700); w, b = tsize(payload, f); bw = int(w + 70); bh = 120
        im = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, bw - 1, bh - 1), 36, fill=bg)
        d.text((35 - b[0], 82), payload, font=f, fill=TEAL_D, direction='rtl', anchor='ls'); return im
    p, dish, shop, pr = payload; bw, bh = 640, 560
    im = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, bw - 1, bh - 1), 36, fill=bg)
    ph = cover(img(p), bw - 24, 370); m = Image.new('L', ph.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, ph.width - 1, ph.height - 1), 28, fill=255)
    ph.putalpha(m); im.alpha_composite(ph, (12, 12))
    text_r(d, bw - 30, 452, dish, F(54), fill=TEAL_D)
    text_r(d, bw - 30, 520, shop, F(38, 700), fill=MUTED)
    d.text((30, 520), f'{pr} شيكل', font=F(54), fill=TEAL, anchor='ls', direction='rtl'); return im
BUBS = [bubble_img(w, k, p) for _, w, k, p in MSGS]
def chat(base, t):
    base.paste(Image.new('RGBA', (W, H), CREAM), (0, 0)); d = ImageDraw.Draw(base)
    # subtle dots pattern
    for yy in range(TOPBAR + 40, H, 90):
        for xx in range(40 + (yy // 90 % 2) * 45, W, 90): d.ellipse((xx, yy, xx + 6, yy + 6), fill=(230, 224, 206))
    vis = [i for i, m in enumerate(MSGS) if t >= m[0]]
    gap = 26; heights = [BUBS[i].height for i in vis]
    total = sum(heights) + gap * (len(vis) - 1)
    # newest one animates in: grow from 0
    last = vis[-1]; la = t - MSGS[last][0]; grow = ease_out(la / 0.25)
    total_anim = total - (1 - grow) * (heights[-1] + gap)
    y = min(TOPBAR + 40, BOTTOM - total_anim)
    for j, i in enumerate(vis):
        b = BUBS[i]; who = MSGS[i][1]
        if i == last:
            s = pop_scale(la, 0.22)
            if s <= 0.02: break
            bb = b.resize((max(1, int(b.width * s)), max(1, int(b.height * s))), Image.BICUBIC)
        else: bb = b
        x = W - 50 - bb.width if who == 'me' else 50
        base.alpha_composite(bb, (int(x), int(y)))
        y += b.height + gap
    # top bar (drawn last so scrolled bubbles go under it)
    d = ImageDraw.Draw(base)
    d.rectangle((0, 0, W, TOPBAR), fill=TEAL)
    d.ellipse((W - 380, 175, W - 240, 315), fill=MINT); text_c(d, W - 310, 280, 'ت', F(84), fill=TEAL_D)
    text_r(d, W - 410, 245, 'تيتا', F(70), fill=WHITE)
    typing = any(0 < MSGS[k][0] - t < 0.6 and MSGS[k][1] == 'her' for k in range(len(MSGS)))
    text_r(d, W - 410, 305, 'عم تكتب…' if typing else 'أم الغنم', F(40, 700), fill=MINT)
    if t >= TSTAMP:
        lt = t - TSTAMP
        base.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(110 * max(0, 1 - lt / 0.12)))))
        box_text(base, W / 2, 820, 'تيتا راضية', F(96), bg=MINT, fg=TEAL_D, scale=punch(lt, 0.22, 0.5), rot=-5)
def payoff(base, t):
    lt = t - TF
    ph = cover(img('img/b_kabab.webp'), W, H, scale=1.1 + 0.03 * lt).filter(ImageFilter.GaussianBlur(8))
    base.alpha_composite(ph); base.alpha_composite(Image.new('RGBA', (W, H), (3, 78, 84, 185)))
    d = ImageDraw.Draw(base)
    box_text(base, W / 2, 600, 'منوصّل لدبورية', F(92), bg=WHITE, fg=TEAL_D, scale=pop_scale(lt))
    box_text(base, W / 2, 760, 'وللقرى المجاورة', F(92), bg=MINT_BOX, scale=pop_scale(lt - 0.35), rot=-2)
    if lt > 0.8:
        text_c(d, W / 2, 1000, 'إكسال · الشبلي · أم الغنم · الناعورة', F(54, 700), fill=CREAM)
    if lt > 1.2:
        box_text(base, W / 2, 1200, 'والتوصيل بدبورية 15 شيكل', F(66), bg=TEAL, fg=WHITE, scale=pop_scale(lt - 1.2))
def lock(base, t):
    bg = cover(img('img/b_cheese.webp'), W, H, scale=1.2).filter(ImageFilter.GaussianBlur(30))
    base.alpha_composite(bg); base.alpha_composite(Image.new('RGBA', (W, H), (2, 52, 58, 170)))
    d = ImageDraw.Draw(base)
    d.text((W / 2, 560), '12:47', font=F(200), fill=WHITE, anchor='ms')
    text_c(d, W / 2, 650, 'الإثنين', F(54, 700), fill=CREAM)
    s = punch(t, 0.25, 0.08)
    if s:
        cw, chh = 960, 300
        c = Image.new('RGBA', (cw, chh), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
        cd.rounded_rectangle((0, 0, cw - 1, chh - 1), 48, fill=(255, 255, 255, 240))
        cd.ellipse((cw - 150, 40, cw - 40, 150), fill=MINT); text_c(cd, cw - 95, 125, 'ت', F(66), fill=TEAL_D)
        text_r(cd, cw - 175, 110, 'تيتا', F(60), fill=TEAL_D)
        cd.text((40, 105), 'هسا', font=F(40, 700), fill=MUTED, anchor='ls', direction='rtl')
        text_r(cd, cw - 50, 235, 'ولك يمّا، مين بيوصل لأم الغنم؟', F(62, 900), fill=TEAL_D)
        c = c.resize((int(cw * s), int(chh * s)), Image.BICUBIC)
        base.alpha_composite(c, (W // 2 - c.width // 2, 900 - c.height // 2))
def draw(base, t):
    if t < 1.2: lock(base, t)
    elif t < TF: chat(base, t)
    elif t < TE: payoff(base, t)
    else: end_card(base, t - TE); return
    icon(base)
SFX = [('ding', 0.05), ('hit', 0.05), ('whoosh', 1.12)]
for tm, who, kind, _ in MSGS: SFX += [('bubble' if who == 'her' else 'pop', tm), ('whoosh', tm - 0.08)] if kind == 'food' else [('bubble' if who == 'her' else 'pop', tm)]
SFX += [('hit', TSTAMP), ('boing', TSTAMP + 0.05), ('whoosh', TF - 0.1), ('hit', TF), ('pop', TF + 0.35), ('pop', TF + 0.8), ('cash', TF + 1.2)]
SFX += [('whoosh', TE - 0.12), ('hit', TE + 0.05), ('pop', TE + 0.35), ('ding', TE + 0.85)]
if __name__ == '__main__':
    print(render('reel_tita_2812', DUR, draw, SFX, sys.argv[1]), DUR)
