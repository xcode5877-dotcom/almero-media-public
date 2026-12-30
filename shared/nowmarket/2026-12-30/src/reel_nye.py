import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from lib import *
import order_reel
# طلبية سهرتك — ليلة راس السنة (31/12، بدون أسعار أصناف). Matador فاتح 12:00–00:00، الأصناف متوفرة بالكتالوج 29/12/2026
cfg = dict(bg='img/n_burger.webp', bg2='img/n_mix.webp', logo='logos/matador-burger.img', shopline='Matador · ليلة راس السنة',
           clock=lambda t: '31.12', sub='آخر ليلة بالسنة', o1='الصحاب جايين', o2='وطلعوا خمسة', tail='وإنتو ركّزوا بالعدّ التنازلي',
           lines=[('img/n_burger.webp', 'برجر 200 غرام', '5× · واحد لكل واحد'), ('img/n_mix.webp', 'ميكس صغير', '2× · للنص'),
                  ('img/n_rings.webp', 'حلقات بصل', '1× · للي بيسرق'), (None, 'توصيل لباب البيت', '')])
draw, SFX, DUR = order_reel.make(cfg)
if __name__ == '__main__':
    print(render('reel_nye_3112', DUR, draw, SFX, sys.argv[1]), DUR)
