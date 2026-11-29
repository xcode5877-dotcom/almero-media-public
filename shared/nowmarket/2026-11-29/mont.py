import sys,glob
from PIL import Image
fs=sys.argv[2:]; ims=[Image.open(f).resize((270,480)) for f in fs]
cols=min(5,len(ims)); rows=(len(ims)+cols-1)//cols
m=Image.new('RGB',(cols*275,rows*485),'white')
for i,im in enumerate(ims): m.paste(im,((i%cols)*275,(i//cols)*485))
m.save(sys.argv[1],quality=85)
