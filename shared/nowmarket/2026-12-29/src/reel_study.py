import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from lib import *
import order_reel
# طلبية سهرتك — ليلة الدراسة (30/12، بدون أسعار أصناف). بيتسا النور فاتح 18:00–23:30، الأصناف متوفرة بالكتالوج 29/12/2026
def clock(t):
    p = ease_out((t - 0.3) / 1.2); mins = int(19 * 60 + p * 150) % (24 * 60)
    return f'{mins // 60:02d}:{mins % 60:02d}'
cfg = dict(bg='img/bigpizza.webp', bg2='img/cheese.webp', logo='logos/pizza-alnour.img', shopline='بيتسا النور · ليلة دراسة',
           clock=clock, sub='المسا', o1='بكرا امتحان', o2='والدماغ بدّه أكل', tail='وإنت ركّز بالدراسة',
           lines=[('img/bigpizza.webp', 'بيتسا كبير', '1× · للتلاتة'), ('img/cheese.webp', 'أصابع جبنة', '1× · للمراجعة'),
                  ('img/cola.webp', 'كولا كبير', '1× · عشان نصحصح'), (None, 'توصيل لباب البيت', '')])
draw, SFX, DUR = order_reel.make(cfg)
if __name__ == '__main__':
    print(render('reel_study_3012', DUR, draw, SFX, sys.argv[1]), DUR)
