# ريل 3/12 «جروب العيلة: مين جاي عالغدا؟» شاشة شات (موشن، بدون تصوير)
import sys; from nm import *
OUT = sys.argv[1]; DUR = 18.0
NAMES = {'ماما': '#C2185B', 'خالد': '#1565C0', 'رنا': '#6A1B9A', 'أبو سامي': '#2E7D32', 'ستّي': '#E65100', 'سامي': '#00838F', 'هبة': '#AD1457'}
M = [  # (وقت، نوع، مين، نص)
 (-0.2, 'msg', 'ماما', 'مين جاي عالغدا الجمعة؟'),
 (2.5, 'seen', '', 'شافوها 14… وولا رد'),
 (4.6, 'msg', 'ماما', 'عاملة مقلوبة'),
 (5.2, 'msg', 'خالد', 'أنا جاي'), (5.55, 'msg', 'رنا', 'جاي ومعي الولاد'), (5.9, 'msg', 'أبو سامي', 'احجزولي مطرحي'),
 (6.25, 'msg', 'ستّي', 'أنا من الصبح هون'), (6.6, 'msg', 'سامي', 'جاااي'), (6.95, 'msg', 'هبة', 'وأنا وجوزي'),
 (8.4, 'msg', 'ماما', 'طيب… مين بيجيب الحلو والمشروب؟'),
 (10.0, 'sys', '', 'خالد غادر المجموعة'),
 (11.4, 'msg', 'رنا', 'خلص ماما، بنطلبهم من NOW Market'),
 (12.6, 'msg', 'ماما', 'وليش ما حكيتوا من الأول؟'),
]
CAP = [(-0.3, 'ماما بالجروب…'), (2.5, 'وسكوت…'), (4.6, 'بس استنّى…'), (5.2, '6 ردود بثانيتين'), (8.4, 'وهون الامتحان الحقيقي'), (10.0, 'وسكوت مرة ثانية'), (11.4, 'الحل وصل'), (13.4, 'ابعتها لجروب العيلة')]
FZ = [(2.5, 4.5), (10.0, 11.3)]
EN = 15.0
CUTS = [0, 2.5, 4.6, 5.2, 8.4, 10.0, 11.4, 13.4]
TOP, BOT = 560, 1540
def bubble(kind, who, s):
    if kind == 'msg':
        fs = 58; w = min(940, max(tw(s, fs, 'Bold'), tw(who, 38, 'ExtraBold')) + 80); h = 182
        c = card(w, h, '#FFFFFF', 34, 50); d = ImageDraw.Draw(c)
        txt(d, (w + 20 - 40, 70), who, 38, NAMES.get(who, TD), 'ExtraBold', 'rm')
        while tw(s, fs, 'Bold') > w - 80: fs -= 1
        txt(d, (w + 20 - 40, 140), s, fs, '#1B1B1B', 'Bold', 'rm')
        return c
    if kind == 'seen':
        w = tw(s, 40, 'ExtraBold') + 130; c = Image.new('RGBA', (w + 40, 90), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
        d.rounded_rectangle((20, 10, w + 20, 80), 35, fill=(0, 0, 0, 70))
        for ox in (0, 18):
            x = w - 50 + ox; d.line((x - 22, 45, x - 10, 58, x + 12, 30), fill=MINT, width=6)
        txt(d, (w - 90, 44), s, 40, '#FFFFFF', 'ExtraBold', 'rm')
        return c
    w = tw(s, 38, 'Bold') + 70; c = Image.new('RGBA', (w + 40, 90), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((20, 14, w + 20, 76), 31, fill='#FFF3C4'); txt(d, ((w + 40) / 2, 44), s, 38, '#6D5B00', 'Bold')
    return c
B = [bubble(k, w, s) for _, k, w, s in M]
GAP = 14
def header(d):
    d.rounded_rectangle((60, 410, W - 60, 540), 36, fill='#0A5F64')
    d.ellipse((W - 190, 427, W - 94, 523), fill=MINT); txt(d, (W - 142, 472), 'ع', 52, DARK)
    txt(d, (W - 215, 450), 'العيلة', 50, '#FFFFFF', 'Black', 'rm')
    txt(d, (W - 215, 505), 'ماما، بابا، خالد، رنا، ستّي +9', 32, MINT, 'Bold', 'rm')
def chat(t):
    lay = Image.new('RGBA', (W, BOT - TOP), (0, 0, 0, 0))
    vis = [i for i, m in enumerate(M) if t >= m[0]]
    hs = [B[i].height - 18 + GAP for i in vis]; total = sum(hs)
    # تمرير ناعم: آخر رسالة بتدفع اللي فوق
    last = vis[-1]; k = ease((t - M[last][0]) / 0.25)
    off = max(0, total - (BOT - TOP) - (1 - k) * hs[-1] * 0.0)
    prev_total = total - hs[-1]; prev_off = max(0, prev_total - (BOT - TOP))
    off = prev_off + (off - prev_off) * k
    y = -off
    for j, i in enumerate(vis):
        b = B[i]; kind = M[i][1]
        s = back((t - M[i][0]) / 0.3) if i == last else 1
        if kind == 'msg': cx = W - 50 - b.width / 2 + 20
        else: cx = W / 2
        if s > 0.02: paste(lay, b, cx, y + b.height / 2, 0.6 + 0.4 * s, min(1, s + 0.2))
        y += hs[j]
    return lay
def scene(t):
    im = bg(); d = ImageDraw.Draw(im); icon(im); header(d)
    im.alpha_composite(chat(t), (0, TOP))
    cap = [c for c in CAP if t >= c[0]][-1]
    kk = back((t - cap[0]) / 0.3)
    st = sticker(cap[1], 60, MINT if cap[0] != 13.4 else '#FFFFFF', DARK, -4 if int(cap[0]) % 2 else 4)
    paste(im, st, W / 2, 1650, kk)
    return im
def frame(t):
    if t >= EN: return end_frame(scene(EN - 0.01), t - EN, 'العيلة جاي؟ الطلب علينا')
    tt = t
    for a, b in FZ:
        if a + 0.35 <= t < b: tt = a + 0.35
    im = scene(tt)
    for a, b in FZ:
        if a + 0.35 <= t < b:
            im = freeze(im); dx, dy = shake(t, a + 0.35, 0.35, 16)
            im.alpha_composite(sticker([c for c in CAP if c[0] <= a][-1][1], 60, MINT, DARK, 4), (int(W / 2 - 300 + dx), int(1580 + dy))) if False else None
            paste(im, sticker([c for c in CAP if c[0] <= a][-1][1], 64, MINT, DARK, 4), W / 2 + dx, 1650 + dy, 1)
    return punch(im, t, CUTS + [EN])
render(frame, OUT, DUR, sys.argv)
