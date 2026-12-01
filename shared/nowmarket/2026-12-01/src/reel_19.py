import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from lib import *
# «كل واحد بدّه إشي» — 19 محل بتطبيق واحد. أسعار كتالوج التطبيق 1/12/2026
ITEMS = [
    ('img/08.webp', 'logos/fee-sushi.img', 'FEE SUSHI', 'رول سلمون', 53),
    ('img/11.webp', 'logos/foad.img', 'شوارما وفلافل فؤاد', 'لفة شاورما', 48),
    ('img/10.webp', 'logos/buffalo-28.img', 'BUFFALO28', 'بيتزا ببروني', 90),
    ('img/09.webp', 'logos/matador-burger.img', 'Matador Burger', 'برجر 200 غرام', 53),
    ('img/14.webp', 'logos/abujabr.img', 'مشاوي أبو الجبر', 'وجبة ميكس مشكل', 116),
    ('img/23.webp', 'logos/store-1772815941301.img', 'قشطوطة', 'قشطوطة', 37),
    ('img/15.webp', 'logos/lava-cafe.img', 'lava cafe', 'كعكة سان سباستيان', 39),
    ('img/21.webp', 'logos/burger-bar.img', 'burger bar', 'سماش برجر', 63),
]
HOOK = [(0.0, 'img/08.webp', 'إنت بدك سوشي'), (0.6, 'img/11.webp', 'هو بدّه شاورما'), (1.2, 'img/23.webp', 'وهي بدها حلو')]
T1 = 1.9      # freeze "وين نطلب؟"
T0 = 2.7; STEP = 1.2
TG = T0 + STEP * len(ITEMS)
TE = TG + 1.9
DUR = TE + 2.6
def draw(base, t):
    if t < T1:
        # three strips stack in, each with punch
        sh = H // 3
        for i, (at, im, txt) in enumerate(HOOK):
            lt = t - at
            if lt < 0: continue
            sl = 1 - ease_out(lt / 0.2)
            c = cover(img(im), W, sh, scale=punch(lt, 0.25, 0.15))
            base.alpha_composite(c, (int((W if i % 2 == 0 else -W) * sl), i * sh))
        d = ImageDraw.Draw(base)
        for i, (at, im, txt) in enumerate(HOOK):
            lt = t - at
            if lt < 0.1: continue
            box_text(base, W / 2, i * sh + sh // 2 + (90 if i == 0 else 0), txt, F(82), bg=WHITE if i != 1 else MINT_BOX, fg=TEAL_D if i != 1 else WHITE, scale=pop_scale(lt - 0.1), rot=(-2, 2, -2)[i])
        icon(base); return
    if t < T0:
        lt = t - T1
        # freeze: desaturate strips + big question
        sh = H // 3
        for i, (at, im, txt) in enumerate(HOOK):
            c = cover(img(im), W, sh).convert('L').convert('RGBA'); base.alpha_composite(c, (0, i * sh))
        base.alpha_composite(Image.new('RGBA', (W, H), (3, 78, 84, 150)))
        box_text(base, W / 2, H // 2, 'ومن وين نطلب؟!', F(110), bg=WHITE, fg=TEAL_D, scale=punch(lt, 0.2, 0.35), rot=-3)
        icon(base); return
    if t < TG:
        k = int((t - T0) // STEP); lt = t - T0 - k * STEP
        im, lg, shop, dish, pr = ITEMS[k]
        sl = 1 - ease_out(lt / 0.18); dirx = 1 if k % 2 == 0 else -1
        ph = cover(img(im), W, H, scale=punch(lt - 0.15, 0.25, 0.1) * (1 + 0.04 * lt))
        base.alpha_composite(ph, (int(dirx * W * sl), 0))
        shade(base, 900, H, 230); shade(base, 0, 520, 140, up=True)
        d = ImageDraw.Draw(base)
        box_text(base, W / 2, 430, f'{k + 1} من 19 محل', F(52), bg=TEAL)
        if lt > 0.12:
            rl = round_logo(lg, 150); s = pop_scale(lt - 0.12)
            if s > 0.05:
                r2 = rl.resize((max(1, int(rl.width * s)), max(1, int(rl.height * s))))
                base.alpha_composite(r2, (W // 2 - r2.width // 2, 1030 - r2.height // 2))
        if lt > 0.2:
            d = ImageDraw.Draw(base)
            text_c(d, W / 2, 1185, shop, F(54, 700), fill=CREAM)
            text_c(d, W / 2, 1300, dish, F(96))
        box_text(base, W / 2, 1450, f'{pr} شيكل', F(66), bg=MINT_BOX, scale=pop_scale(lt - 0.4))
        icon(base); return
    if t < TE:
        lt = t - TG
        # mosaic of 8 fills screen, then message
        gw, gh = W // 2, H // 4
        for i, it in enumerate(ITEMS):
            a = pop_scale(lt - 0.05 * i, 0.22)
            if a <= 0: continue
            c = cover(img(it[0]), gw - 10, gh - 10)
            if a != 1: c = c.resize((max(1, int(c.width * a)), max(1, int(c.height * a))))
            x = (1 - i % 2) * gw + gw // 2; y = (i // 2) * gh + gh // 2
            base.alpha_composite(c.convert('RGBA'), (x - c.width // 2, y - c.height // 2))
        if lt > 0.5: base.alpha_composite(Image.new('RGBA', (W, H), (3, 78, 84, int(150 * min(1, (lt - 0.5) / 0.2)))))
        box_text(base, W / 2, 760, '19 محل', F(150), bg=WHITE, fg=TEAL_D, scale=pop_scale(lt - 0.55), rot=-2)
        box_text(base, W / 2, 1000, 'بتطبيق واحد', F(96), bg=MINT_BOX, scale=pop_scale(lt - 0.85))
        box_text(base, W / 2, 1200, 'والتوصيل 15 شيكل بس', F(70), bg=TEAL, scale=pop_scale(lt - 1.15))
        return
    end_card(base, t - TE)
SFX = []
for at, _, _ in HOOK: SFX += [('whoosh', max(0, at - 0.05)), ('hit', at + 0.15), ('pop', at + 0.1)]
SFX += [('scratch', T1), ('hit', T1 + 0.02)]
for k in range(len(ITEMS)):
    t = T0 + k * STEP; SFX += [('whoosh', t - 0.1), ('hit', t + 0.15), ('pop', t + 0.4)]
SFX += [('whoosh', TG - 0.1)] + [('pop', TG + 0.05 * i) for i in range(8)] + [('hit', TG + 0.55), ('boing', TG + 0.85), ('cash', TG + 1.15)]
SFX += [('whoosh', TE - 0.12), ('hit', TE + 0.05), ('pop', TE + 0.35), ('ding', TE + 0.85)]
if __name__ == '__main__':
    print(render('reel_19_0312', DUR, draw, SFX, sys.argv[1]), DUR)
