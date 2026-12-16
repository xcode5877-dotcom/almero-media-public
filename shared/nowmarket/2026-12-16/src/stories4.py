import sys; sys.path.insert(0,'.')
from lib import *
# ستوريز 17–20/12 — نفس صور 13–16/12 اللي ما نزلت (#376)، أسعار الكتالوج 16/12/2026
S=[('story_1712','img/s1.webp','logos/sandwich.img','ساندويش','جابيتا شوارما دجاج',32,'غدا الخميس','الليلة 6:00 · تيتا بتسأل'),
   ('story_1812','img/s3.webp','logos/بيتسا-اشرف.img','بيتسا اشرف','بيتسا عائلية',63,'عشا الجمعة','بكرا 7:00 · فاتورة ليلة الدراسة'),
   ('story_1912','img/s4.webp','logos/caramela-coffe.img','CARAMELA COFFE','5 دوناتس',32,'حلو السبت','الليلة 7:00 · فاتورة ليلة الدراسة'),
   ('story_2012','img/s2.webp','logos/milora.img','milora','سوشي بنكيك',32,'حلو الأحد','اطلب من التطبيق هسا')]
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
im.save('../stories_preview_1712.jpg',quality=85)
