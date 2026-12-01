import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from lib import *
# فاتورة سهرتك — نسخة حقيقية: طلبية Mr.Crispy لـ4 شباب. أسعار كتالوج التطبيق 1/12/2026
LINES = [  # (img, text, qty, price)
    ('img/16.webp', 'وجبة مسحب 4 قطع', '2× · مع شيبس وكولا', 96),
    ('img/17.webp', '13 جنحان كرسبي', '1× · مع شيبس', 42),
    (None, 'توصيل لباب البيت', '', 15),
]
TOTAL = 153
T1 = 2.1           # receipt starts
LT = [T1 + 0.5, T1 + 1.5, T1 + 2.5]  # lines
TT = T1 + 3.8      # total
TS = TT + 1.1      # per person stamp
TF = TS + 1.8      # payoff: 15 big
TE = TF + 2.3
DUR = TE + 2.6
def receipt(base, t):
    # cream background with photo blurred
    bg = cover(img('img/13.webp'), W, H).filter(ImageFilter.GaussianBlur(18))
    base.alpha_composite(bg); base.alpha_composite(Image.new('RGBA', (W, H), (3, 78, 84, 170)))
    # paper rises
    lt = t - T1; py = int(1920 * (1 - ease_out(lt / 0.35)))
    px0, px1 = 90, W - 90; top = 320 + py
    paper = Image.new('RGBA', (px1 - px0, 1120), (255, 255, 255, 255))
    d = ImageDraw.Draw(paper); pw = paper.width
    # zigzag bottom
    for x in range(0, pw, 40): d.polygon([(x, 1120), (x + 20, 1100), (x + 40, 1120)], fill=(0, 0, 0, 0))
    text_c(d, pw / 2, 100, 'فاتورة سهرتك', F(76), fill=TEAL_D)
    rl = round_logo('logos/mr-crispy.img', 70); paper.alpha_composite(rl, (pw // 2 + 60, 128))
    text_r(d, pw // 2 + 40, 182, 'Mr.Crispy', F(44, 700), fill=(68, 134, 136))
    d.line((40, 225, pw - 40, 225), fill=(200, 200, 200), width=3)
    y = 250
    for i, (im, txt, q, pr) in enumerate(LINES):
        ll = t - LT[i]
        if ll < 0: break
        s = min(1, ll / 0.15); yy = y + int(30 * (1 - s))
        if im:
            th = cover(img(im), 220, 170); m = Image.new('L', th.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 219, 169), 18, fill=255)
            th.putalpha(m); paper.alpha_composite(th, (pw - 40 - 220, yy))
            text_r(d, pw - 40 - 240, yy + 70, f'{q} {txt}' if False else txt, F(46, 900), fill=TEAL_D)
            if q: text_r(d, pw - 40 - 240, yy + 135, q, F(48, 700), fill=(68, 134, 136))
        else:
            text_r(d, pw - 40, yy + 80, txt, F(54, 900), fill=TEAL_D)
        d.text((40, yy + (135 if im else 80)), str(pr), font=F(72), fill=TEAL_D, anchor='ls')
        y += 215
    if t >= TT:
        d.line((40, y + 10, pw - 40, y + 10), fill=TEAL_D, width=4)
        text_r(d, pw - 40, y + 110, 'المجموع', F(80), fill=TEAL_D)
        d.text((40, y + 110), f'{TOTAL} شيكل', font=F(80), fill=TEAL_D, anchor='ls', direction='rtl')
    base.alpha_composite(paper, (px0, top))
    if t >= TS:
        box_text(base, W / 2, top + 1190, 'يعني أقل من 39 شيكل للواحد', F(62), bg=MINT_BOX, scale=punch(t - TS, 0.22, 0.4), rot=-4)
def draw(base, t):
    if t < T1:
        ph = cover(img('img/13.webp'), W, H, scale=punch(t, 0.3, 0.2) * (1 + 0.04 * t))
        base.alpha_composite(ph); shade(base, 760, H, 220); shade(base, 0, 600, 120, up=True)
        box_text(base, W / 2, 1120, 'سهرة سبت · 4 شباب', F(96), bg=WHITE, fg=TEAL_D, scale=pop_scale(t))
        if t > 0.6: box_text(base, W / 2, 1250, 'وولا حدا بدّه يطلع', F(78), bg=MINT_BOX, scale=pop_scale(t - 0.6), rot=2)
        if t > 1.2: box_text(base, W / 2, 1420, 'خلّينا نشوف الفاتورة', F(60), bg=TEAL, scale=pop_scale(t - 1.2))
        icon(base); return
    if t < TF:
        receipt(base, t); icon(base); return
    if t < TE:
        lt = t - TF
        ph = cover(img('img/17.webp'), W, H, scale=1.08 + 0.03 * lt).filter(ImageFilter.GaussianBlur(6))
        base.alpha_composite(ph); base.alpha_composite(Image.new('RGBA', (W, H), (3, 78, 84, 175)))
        d = ImageDraw.Draw(base)
        box_text(base, W / 2, 640, 'والتوصيل؟', F(90), bg=WHITE, fg=TEAL_D, scale=pop_scale(lt))
        s = punch(lt - 0.35, 0.25, 0.5)
        if lt > 0.35:
            f = F(int(330 * s)); text_c(d, W / 2, 1120, '15', f, fill=MINT)
            text_c(d, W / 2, 1180, 'شيكل بس بدبورية', F(78), fill=WHITE)
        box_text(base, W / 2, 1360, 'أرخص توصيل بالمنطقة', F(72), bg=MINT_BOX, scale=pop_scale(lt - 0.8), rot=-2)
        icon(base); return
    end_card(base, t - TE)
SFX = [('hit', 0.0), ('pop', 0.0), ('pop', 0.6), ('pop', 1.2), ('whoosh', T1 - 0.1), ('hit', T1 + 0.3)]
for i, at in enumerate(LT): SFX += [('bubble', at), ('pop', at + 0.05)]
SFX += [('cash', TT), ('hit', TS), ('boing', TS + 0.05), ('whoosh', TF - 0.1), ('pop', TF), ('hit', TF + 0.35), ('cash', TF + 0.4), ('pop', TF + 0.8)]
SFX += [('whoosh', TE - 0.12), ('hit', TE + 0.05), ('pop', TE + 0.35), ('ding', TE + 0.85)]
if __name__ == '__main__':
    print(render('reel_bill_0512', DUR, draw, SFX, sys.argv[1]), DUR)
