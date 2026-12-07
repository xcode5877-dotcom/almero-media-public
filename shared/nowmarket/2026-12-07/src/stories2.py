import sys; sys.path.insert(0,'.')
from lib import *
S=[('story_0812','img/s1.img','logos/sandwich.img','ساندويش','باجيت شنيتسل',37,'غدا اليوم','بكرا 5:00 · تحدّي الـ50 شيكل'),
   ('story_0912','img/s2.img','logos/blue-bar.img','blue bar','نوتيلا بار',27,'حلو اليوم','الليلة 5:00 · تحدّي الـ50 شيكل'),
   ('story_1012','img/s3.img','logos/pizza-alnour.img','بيتسا النور','بيتسا',63,'عشا الخميس','الليلة 6:00 · 19 محل بتطبيق واحد'),
   ('story_1112','img/s5c.img','logos/buffalo-28.img','BUFFALO28','لفائف بيتزا ببروني',48,'سهرة الجمعة','جمعة مباركة'),
   ('story_1212','img/s5.img','logos/matador-burger.img','Matador Burger','برجر 260 غرام',63,'عشا السبت','الليلة 7:00 · فاتورة سهرتك')]
for name,im,lg,shop,dish,pr,tag,foot in S:
  b=Image.new('RGBA',(W,H),TEAL_D); b.alpha_composite(cover(img(im),W,1180),(0,0))
  shade(b,800,1180,200); d=ImageDraw.Draw(b)
  box_text(b,W/2,330,tag,F(72),bg=WHITE,fg=TEAL_D,rot=-2); icon(b)
  y=1290
  if lg:
    rl=round_logo(lg,130); b.alpha_composite(rl,(W//2-rl.width//2,1080))
  d=ImageDraw.Draw(b)
  text_c(d,W/2,y,shop,F(56,700),fill=CREAM); text_c(d,W/2,y+120,dish,F(100 if len(dish)<14 else 84))
  box_text(b,W/2,y+240,f'{pr} شيكل بالتطبيق',F(64),bg=MINT_BOX)
  text_c(d,W/2,y+390,'والتوصيل 15 شيكل بدبورية',F(58),fill=WHITE)
  box_text(b,W/2,y+500,foot,F(50),bg=TEAL,fg=MINT)
  b.convert('RGB').save(f'out/{name}.jpg',quality=90)
from PIL import Image as I
im=I.new('RGB',(270*len(S),480))
for i,s in enumerate(S): im.paste(I.open(f'out/{s[0]}.jpg').resize((270,480)),(270*i,0))
im.save('out/stories_preview_0812.jpg',quality=85)
