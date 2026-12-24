import sys; sys.path.insert(0,'.')
from lib import *
# ستوريز 25–31/12 — أسعار كتالوج التطبيق انفحصت 24/12/2026، كل المحلات فاتحة وبتستقبل طلبات
S=[('story_2512','img/s1.webp','logos/sandwich.img','ساندويش','جابيتا شوارما دجاج',32,'غدا الجمعة','بكرا 7:00 · تالت مرة برنّ'),
   ('story_2612','img/s2.webp','logos/milora.img','milora','سوشي بنكيك',32,'حلو السبت','الليلة 7:00 · تالت مرة برنّ'),
   ('story_2712','img/s3.webp','logos/بيتسا-اشرف.img','بيتسا اشرف','بيتسا عائلية',63,'عشا الأحد','بكرا 7:00 · تيتا بتسأل'),
   ('story_2812','img/st_kabab.webp','logos/--.img','مشاوي ابو الجبر','بيتا كباب',32,'عشا الإثنين','الليلة 7:00 · تيتا بتسأل'),
   ('story_2912','img/st_lotus.webp','logos/blue-bar.img','blue bar','لوتوس',32,'حلو الثلاثا','بكرا 5:00 · ليلة الدراسة'),
   ('story_3012','img/st_pburger.webp','logos/milora.img','milora','برجر بنكيك',42,'حلو الأربعا','الليلة 5:00 · ليلة الدراسة'),
   ('story_3112','img/st_moz.webp','logos/matador-burger.img','Matador Burger','أصابع موتسريلا',32,'آخر يوم بالسنة','الليلة 6:00 · فاتورة راس السنة')]
for name,im,lg,shop,dish,pr,tag,foot in S:
  b=Image.new('RGBA',(W,H),TEAL_D); b.alpha_composite(cover(img(im),W,1180),(0,0))
  shade(b,800,1180,200); d=ImageDraw.Draw(b)
  box_text(b,W/2,330,tag,F(72),bg=WHITE,fg=TEAL_D,rot=-2); icon(b)
  y=1290
  rl=round_logo(lg,130); b.alpha_composite(rl,(W//2-rl.width//2,1080))
  d=ImageDraw.Draw(b)
  text_c(d,W/2,y,shop,F(56,700),fill=CREAM); text_c(d,W/2,y+120,dish,F(100 if len(dish)<14 else 84))
  box_text(b,W/2,y+240,f'{pr} شيكل بالتطبيق',F(64),bg=MINT_BOX)
  text_c(d,W/2,y+390,'والتوصيل 15 شيكل بدبورية',F(58),fill=WHITE)
  box_text(b,W/2,y+500,foot,F(50),bg=TEAL,fg=MINT)
  b.convert('RGB').save(f'../{name}.jpg',quality=90)
from PIL import Image as I
im=I.new('RGB',(270*len(S),480))
for i,s in enumerate(S): im.paste(I.open(f'../{s[0]}.jpg').resize((270,480)),(270*i,0))
im.save('../stories_preview_2512.jpg',quality=85)
