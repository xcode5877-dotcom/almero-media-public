import sys; sys.path.insert(0,'.')
from lib import *
# ستوريز 31/12–3/1 (التوصيل 17 من 30/12) — بدون أسعار أصناف (قرار فواز 29/12). الأصناف متوفرة والمحلات فاتحة الساعة 13:00 (كتالوج 29/12/2026)
S=[('story_3112','img/st_moz.webp','logos/matador-burger.img','Matador Burger','أصابع موتسريلا','آخر يوم بالسنة','الليلة 6:00 · طلبية راس السنة'),
   ('story_0101','img/k_bathinjan.webp','logos/-1.img','مخبز القريه','باذنجان','فطور أول يوم بالسنة','بكرا 7:00 · تيتا بتسأل'),
   ('story_0201','img/s3.webp','logos/بيتسا-اشرف.img','بيتسا اشرف','بيتسا عائلية','غدا السبت','الليلة 7:00 · تيتا بتسأل'),
   ('story_0301','img/st_lotus.webp','logos/blue-bar.img','blue bar','لوتوس','حلو الأحد','فاتح من الساعة 1:00')]
for name,im,lg,shop,dish,tag,foot in S:
  b=Image.new('RGBA',(W,H),TEAL_D); b.alpha_composite(cover(img(im),W,1180),(0,0))
  shade(b,800,1180,200); d=ImageDraw.Draw(b)
  box_text(b,W/2,330,tag,F(72 if len(tag)<14 else 64),bg=WHITE,fg=TEAL_D,rot=-2); icon(b)
  y=1290
  rl=round_logo(lg,130); b.alpha_composite(rl,(W//2-rl.width//2,1080))
  d=ImageDraw.Draw(b)
  text_c(d,W/2,y,shop,F(56,700),fill=CREAM); text_c(d,W/2,y+120,dish,F(100 if len(dish)<14 else 84))
  box_text(b,W/2,y+240,'اطلبها هسا من التطبيق',F(60),bg=MINT_BOX)
  text_c(d,W/2,y+390,'والتوصيل 17 شيكل بدبورية',F(58),fill=WHITE)
  box_text(b,W/2,y+500,foot,F(50),bg=TEAL,fg=MINT)
  b.convert('RGB').save(f'../{name}.jpg',quality=90)
from PIL import Image as I
im=I.new('RGB',(270*len(S),480))
for i,s in enumerate(S): im.paste(I.open(f'../{s[0]}.jpg').resize((270,480)),(270*i,0))
im.save('../stories_preview_3112.jpg',quality=85)
