"""«طلبية سهرتك» — نسخة بدون أسعار أصناف (قرار فواز 29/12/2026).
بدل الأرقام: صح على كل صنف، ختم «تمّ الطلب»، و«الأسعار كلها بالتطبيق». أجرة التوصيل 17 (من 30/12) بتضل (سعرنا)."""
from lib import *
MUTED = (68, 134, 136)

def check(d, cx, cy, r=34, on=1.0):
    if on <= 0: return
    rr = r * on
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=MINT_BOX)
    if on > 0.6:
        d.line([(cx - 14, cy + 1), (cx - 3, cy + 13), (cx + 16, cy - 12)], fill=WHITE, width=8, joint='curve')

def make(cfg):
    T1 = 2.7
    LT = [T1 + 0.5, T1 + 1.4, T1 + 2.3, T1 + 3.2]
    TT = T1 + 4.3          # ختم «تمّ الطلب»
    TS = TT + 1.0          # «الأسعار؟ بالتطبيق»
    TF = TS + 1.9
    TE = TF + 2.3
    DUR = TE + 2.6
    LINES = cfg['lines']

    def opener(base, t):
        ph = cover(img(cfg['bg']), W, H, scale=1.25 + 0.03 * t).filter(ImageFilter.GaussianBlur(14))
        base.alpha_composite(ph); base.alpha_composite(Image.new('RGBA', (W, H), (3, 60, 66, 200)))
        d = ImageDraw.Draw(base)
        s = punch(t, 0.25, 0.35)
        cs = cfg['clock'](t)
        d.text((W / 2, 760), cs, font=F(int(250 * s)), fill=MINT if t > 1.5 else WHITE, anchor='ms')
        text_c(d, W / 2, 850, cfg['sub'], F(56, 700), fill=CREAM)
        box_text(base, W / 2, 1060, cfg['o1'], F(104), bg=WHITE, fg=TEAL_D, scale=pop_scale(t - 0.15), rot=-3)
        if t > 1.55: box_text(base, W / 2, 1230, cfg['o2'], F(84), bg=MINT_BOX, scale=pop_scale(t - 1.55), rot=2)
        if t > 2.1: box_text(base, W / 2, 1400, 'خلّينا نشوف الطلبية', F(58), bg=TEAL, scale=pop_scale(t - 2.1))

    def receipt(base, t):
        bg = cover(img(cfg['bg']), W, H).filter(ImageFilter.GaussianBlur(18))
        base.alpha_composite(bg); base.alpha_composite(Image.new('RGBA', (W, H), (3, 78, 84, 170)))
        lt = t - T1; py = int(1920 * (1 - ease_out(lt / 0.35)))
        px0, px1 = 90, W - 90; top = 300 + py; PH = 1140
        paper = Image.new('RGBA', (px1 - px0, PH), (255, 255, 255, 255))
        d = ImageDraw.Draw(paper); pw = paper.width
        for x in range(0, pw, 40): d.polygon([(x, PH), (x + 20, PH - 20), (x + 40, PH)], fill=(0, 0, 0, 0))
        text_c(d, pw / 2, 100, 'طلبية سهرتك', F(76), fill=TEAL_D)
        rl = round_logo(cfg['logo'], 70); paper.alpha_composite(rl, (pw // 2 + 70, 128))
        text_r(d, pw // 2 + 50, 182, cfg['shopline'], F(44, 700), fill=MUTED)
        d.line((40, 225, pw - 40, 225), fill=(200, 200, 200), width=3)
        y = 250
        for i, (im, txt, q) in enumerate(LINES):
            ll = t - LT[i]
            if ll < 0: break
            sc = min(1, ll / 0.15); yy = y + int(30 * (1 - sc))
            on = pop_scale(ll - 0.25, 0.2)
            if im:
                th = cover(img(im), 220, 170); m = Image.new('L', th.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 219, 169), 18, fill=255)
                th.putalpha(m); paper.alpha_composite(th, (pw - 40 - 220, yy))
                text_r(d, pw - 40 - 240, yy + 70, txt, F(50, 900), fill=TEAL_D)
                if q: text_r(d, pw - 40 - 240, yy + 135, q, F(40, 700), fill=MUTED)
                check(d, 80, yy + 85, on=on)
                y += 200
            else:
                text_r(d, pw - 40, yy + 75, txt, F(52, 900), fill=TEAL_D)
                d.text((40, yy + 75), '17', font=F(72), fill=TEAL_D, anchor='ls')
                y += 110
        base.alpha_composite(paper, (px0, top))
        if t >= TT:
            box_text(base, W / 2, top + 1045, 'تمّ الطلب', F(96), bg=MINT, fg=TEAL_D, scale=punch(t - TT, 0.22, 0.6), rot=-8)
        if t >= TS:
            box_text(base, W / 2, top + PH + 80, 'والأسعار؟ كلها بالتطبيق', F(64), bg=WHITE, fg=TEAL_D, scale=pop_scale(t - TS), rot=3)

    def payoff(base, t):
        lt = t - TF
        ph = cover(img(cfg['bg2']), W, H, scale=1.08 + 0.03 * lt).filter(ImageFilter.GaussianBlur(6))
        base.alpha_composite(ph); base.alpha_composite(Image.new('RGBA', (W, H), (3, 78, 84, 175)))
        d = ImageDraw.Draw(base)
        box_text(base, W / 2, 640, 'والتوصيل؟', F(90), bg=WHITE, fg=TEAL_D, scale=pop_scale(lt))
        s = punch(lt - 0.35, 0.25, 0.5)
        if lt > 0.35:
            text_c(d, W / 2, 1120, '17', F(int(330 * s)), fill=MINT)
            text_c(d, W / 2, 1190, 'شيكل بس بدبورية', F(78), fill=WHITE)
        box_text(base, W / 2, 1370, 'ومنوصّل للقرى كمان', F(72), bg=MINT_BOX, scale=pop_scale(lt - 0.8), rot=-2)
        if lt > 1.3: text_c(d, W / 2, 1530, cfg['tail'], F(58, 700), fill=CREAM)

    def draw(base, t):
        if t < T1: opener(base, t)
        elif t < TF: receipt(base, t)
        elif t < TE: payoff(base, t)
        else: end_card(base, t - TE); return
        icon(base)

    SFX = [('hit', 0.0), ('whoosh', 0.0), ('scratch', 0.3), ('pop', 0.15), ('ding', 1.5), ('pop', 1.55), ('pop', 2.1), ('whoosh', T1 - 0.1), ('hit', T1 + 0.3)]
    for at in LT: SFX += [('bubble', at), ('pop', at + 0.27)]
    SFX += [('hit', TT), ('cash', TT + 0.03), ('whoosh', TS - 0.08), ('boing', TS + 0.05), ('whoosh', TF - 0.1), ('pop', TF), ('hit', TF + 0.35), ('cash', TF + 0.4), ('pop', TF + 0.8), ('pop', TF + 1.3)]
    SFX += [('whoosh', TE - 0.12), ('hit', TE + 0.05), ('pop', TE + 0.35), ('ding', TE + 0.85)]
    return draw, SFX, DUR
