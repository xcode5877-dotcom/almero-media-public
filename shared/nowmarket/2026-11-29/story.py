import sys; from nm import *
def base():
    im = bg(); icon(im); return im
def save(im, n): im.convert('RGB').save(n, quality=90)
# 2/12
im = base(); d = ImageDraw.Draw(im)
txt(d, (W/2, 600), 'الليلة 5:00', 110, MINT); txt(d, (W/2, 760), 'كل بلد إلها طلبها…', 86, '#FFFFFF')
for i, v in enumerate(['دبورية', 'إكسال', 'الشبلي', 'أم الغنم', 'الناعورة']):
    x = W/2 + (i % 2 and -1 or 1) * 210 if i < 4 else W/2; y = 940 + (i // 2) * 150
    d.rounded_rectangle((x - 190, y - 55, x + 190, y + 55), 55, fill='#FFFFFF'); txt(d, (x, y - 4), v, 52, TD)
paste(im, sticker('إنت من وين؟', 70, MINT, DARK, -5), W/2, 1450)
save(im, 'story_0212.jpg')
# 3/12
im = base(); d = ImageDraw.Draw(im)
txt(d, (W/2, 600), 'الليلة 6:00', 110, MINT); txt(d, (W/2, 760), 'جروب العيلة…', 96, '#FFFFFF')
c = card(820, 200, '#FFFFFF', 40); cd = ImageDraw.Draw(c)
txt(cd, (800, 80), 'ماما', 40, '#C2185B', 'ExtraBold', 'rm'); txt(cd, (800, 155), 'مين جاي عالغدا الجمعة؟', 60, '#1B1B1B', 'Bold', 'rm')
paste(im, c, W/2, 1010)
txt(d, (W/2, 1230), 'شافوها 14… وولا رد', 58, '#FFFFFF', 'ExtraBold')
paste(im, sticker('بتعرفوا هالجروب؟', 64, MINT, DARK, 4), W/2, 1430)
save(im, 'story_0312.jpg')
# 4/12 الجمعة
im = Image.new('RGBA', (W, H), CREAM); d = ImageDraw.Draw(im); im.alpha_composite(ICON.resize((240, 240), Image.LANCZOS), (W//2 - 120, 400))
txt(d, (W/2, 800), 'جمعة مباركة', 80, TS, 'Bold'); txt(d, (W/2, 930), 'الغدا عند مين اليوم؟', 92, TD)
for i, (a, b) in enumerate([('عند ماما', 'والكل جاي'), ('عندي', 'وبدّي مساعدة'), ('ولا عند حدا', 'منطلب')]):
    y = 1090 + i * 170; d.rounded_rectangle((140, y, 940, y + 140), 40, fill='#FFFFFF'); txt(d, (760, y + 68), a, 58, TD); txt(d, (370, y + 70), b, 42, TS, 'Bold')
txt(d, (W/2, 1640), 'ابعتلنا جوابك بالرسايل', 54, TD, 'ExtraBold')
save(im, 'story_0412.jpg')
# 5/12
im = base(); d = ImageDraw.Draw(im)
txt(d, (W/2, 600), 'الليلة 7:00', 110, MINT); txt(d, (W/2, 760), 'فاتورة سهرتك #3', 96, '#FFFFFF')
c = card(700, 330, '#FFFDF6', 20); cd = ImageDraw.Draw(c)
txt(cd, (370, 90), 'قعدة البنات', 70, TD); txt(cd, (370, 190), 'شاي: 3 أباريق', 50, '#1B1B1B', 'ExtraBold'); txt(cd, (370, 270), 'الثلاجة: فاضية', 50, '#E2574C', 'ExtraBold')
paste(im, c, W/2, 1090)
paste(im, sticker('منشني شلّتك', 70, MINT, DARK, -5), W/2, 1430)
save(im, 'story_0512.jpg')
