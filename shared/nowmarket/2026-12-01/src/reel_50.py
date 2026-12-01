import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from lib import *
# تحدّي الـ50 شيكل — أسعار من كتالوج التطبيق 1/12/2026
ITEMS = [  # (img, logo, shop, dish, price)
    ('img/00.webp', 'logos/foad.img', 'شوارما وفلافل فؤاد', 'بيتا فلافل', 21),
    ('img/05.webp', None, 'طابون البركة', 'صفيحة بلحمة', 20),
    ('img/01.webp', 'logos/qarya.img', 'مخبز القرية', 'بيتزا مارجريتا', 17),
    ('img/02.webp', None, 'من هون وهون', 'أجنحة كريسبي 8 قطع', 27),
    ('img/04.webp', 'logos/caramela-coffe.img', 'CARAMELA COFFE', 'ميلك شيك لوتوس', 21),
    ('img/20.webp', 'logos/milora.img', 'milora', 'وافل', 32),
]
T0, STEP = 2.0, 1.75
TG = T0 + STEP * len(ITEMS)   # grid
TE = TG + 1.7                  # end card
DUR = TE + 2.6
def item_frame(base, t, k, lt):
    im, lg, shop, dish, pr = ITEMS[k]
    # slide in from right + punch
    sl = 1 - ease_out(lt / 0.22); sc = punch(lt - 0.18, 0.3, 0.12)
    ph = cover(img(im), W, H, scale=sc * (1 + 0.03 * lt))
    base.alpha_composite(ph, (int(W * 0.9 * sl), 0))
    shade(base, 860, H, 235)
    shade(base, 0, 520, 150, up=True)
    d = ImageDraw.Draw(base)
    # counter top
    box_text(base, W / 2, 430, 'تحدّي الـ50 شيكل', F(56), bg=TEAL, scale=1.0)
    # shop row
    y = 1140
    if lg:
        rl = round_logo(lg, 92); base.alpha_composite(rl, (W - 90 - rl.width, y - 75))
        text_r(d, W - 90 - rl.width - 22, y, shop, F(48, 700), fill=CREAM)
    else:
        text_r(d, W - 90, y, shop, F(48, 700), fill=CREAM)
    text_r(d, W - 90, y + 115, dish, F(92))
    # math line pops
    s1 = pop_scale(lt - 0.35); s2 = pop_scale(lt - 0.65)
    box_text(base, W / 2, 1420, f'الأكلة {pr} + التوصيل 15', F(56), bg=WHITE, fg=TEAL_D, scale=s1)
    box_text(base, W / 2, 1560, f'المجموع {pr + 15} شيكل', F(70), bg=MINT_BOX, scale=s2, rot=-3 if lt > 0.65 else 0)
    icon(base)
def draw(base, t):
    d = ImageDraw.Draw(base)
    if t < T0:
        # hook: food from the first frame, hard punch, text
        ph = cover(img('img/00.webp'), W, H, scale=punch(t, 0.3, 0.2) * (1 + 0.04 * t))
        base.alpha_composite(ph, (0, 0)); shade(base, 700, H, 210); shade(base, 0, 600, 120, up=True)
        d = ImageDraw.Draw(base)
        box_text(base, W / 2, 1060, 'معك 50 شيكل؟', F(118), bg=WHITE, fg=TEAL_D, scale=pop_scale(t, 0.2))
        if t > 0.55: box_text(base, W / 2, 1260, 'شو بيطلعلك من محلات البلد', F(70), bg=MINT_BOX, scale=pop_scale(t - 0.55))
        if t > 1.05: box_text(base, W / 2, 1420, 'مع التوصيل كمان', F(64), bg=TEAL, scale=pop_scale(t - 1.05))
        icon(base); return
    if t < TG:
        k = int((t - T0) // STEP); item_frame(base, t, k, t - T0 - k * STEP); return
    if t < TE:
        lt = t - TG
        # freeze grid of all 6
        gw, gh = W // 2, 560; top = 420
        for i, it in enumerate(ITEMS):
            a = pop_scale(lt - 0.06 * i, 0.25)
            if a <= 0: continue
            c = cover(img(it[0]), gw - 16, gh - 16)
            if a != 1: c = c.resize((max(1, int(c.width * a)), max(1, int(c.height * a))))
            x = (1 - i % 2) * gw + gw // 2; y = top + (i // 2) * gh + gh // 2
            base.alpha_composite(c.convert('RGBA'), (x - c.width // 2, y - c.height // 2))
        d = ImageDraw.Draw(base)
        box_text(base, W / 2, 300, 'كل وحدة تحت الـ50', F(84), bg=WHITE, fg=TEAL_D, scale=pop_scale(lt - 0.3), rot=2)
        if lt > 0.7: box_text(base, W / 2, 1560, 'والتوصيل 15 شيكل بس', F(70), bg=MINT_BOX, scale=pop_scale(lt - 0.7))
        return
    end_card(base, t - TE)
SFX = [('hit', 0.0), ('pop', 0.0), ('pop', 0.55), ('pop', 1.05)]
for k in range(len(ITEMS)):
    t = T0 + k * STEP; SFX += [('whoosh', max(0, t - 0.12)), ('hit', t + 0.18), ('pop', t + 0.35), ('cash', t + 0.65)]
SFX += [('whoosh', TG - 0.1)] + [('pop', TG + 0.06 * i) for i in range(6)] + [('boing', TG + 0.3), ('pop', TG + 0.7)]
SFX += [('whoosh', TE - 0.12), ('hit', TE + 0.05), ('pop', TE + 0.35), ('ding', TE + 0.85)]
if __name__ == '__main__':
    print(render('reel_50_0212', DUR, draw, SFX, sys.argv[1]), DUR)
