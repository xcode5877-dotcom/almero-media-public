import sys; sys.path.insert(0,'.')
from lib import *
S=[('story_0212','img/08.webp','logos/fee-sushi.img','FEE SUSHI','رول سلمون',53,'محل اليوم','الليلة 5:00 · تحدّي الـ50 شيكل'),
   ('story_0312','img/23.webp','logos/store-1772815941301.img','قشطوطة','قشطوطة',37,'حلو اليوم','الليلة 6:00 · 19 محل بتطبيق واحد'),
   ('story_0412','img/05.webp',None,'طابون البركة','صفيحة بلحمة',20,'فطور الجمعة','جمعة مباركة'),
   ('story_0512','img/14.webp','logos/abujabr.img','مشاوي أبو الجبر','وجبة ميكس مشكل',116,'عشا السبت','الليلة 7:00 · فاتورة سهرتك')]
for name,im,lg,shop,dish,pr,tag,foot in S:
  b=Image.new('RGBA',(W,H),TEAL_D); b.alpha_composite(cover(img(im),W,1180),(0,0))
  shade(b,800,1180,200); d=ImageDraw.Draw(b)
  box_text(b,W/2,330,tag,F(72),bg=WHITE,fg=TEAL_D,rot=-2); icon(b)
  y=1290
  if lg:
    rl=round_logo(lg,130); b.alpha_composite(rl,(W//2-rl.width//2,1080))
  d=ImageDraw.Draw(b)
  text_c(d,W/2,y,shop,F(56,700),fill=CREAM); text_c(d,W/2,y+120,dish,F(100))
  box_text(b,W/2,y+240,f'{pr} شيكل بالتطبيق',F(64),bg=MINT_BOX)
  text_c(d,W/2,y+390,'والتوصيل 15 شيكل بدبورية',F(58),fill=WHITE)
  box_text(b,W/2,y+500,foot,F(50),bg=TEAL,fg=MINT)
  b.convert('RGB').save(f'out/{name}.jpg',quality=90)
from PIL import Image as I
im=I.new('RGB',(270*4,480))
for i,s in enumerate(S): im.paste(I.open(f'out/{s[0]}.jpg').resize((270,480)),(270*i,0))
im.save('out/stories_preview.jpg',quality=85)
