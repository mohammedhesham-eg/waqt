from pathlib import Path
from PIL import Image,ImageDraw
import shutil
import sys
ROOT=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'rebuilt'
for n in [5,12,13]:
 p=ROOT/'portfolio-pages'/f'page-{n:02d}.png';im=Image.open(p)
 if n==5:
  d=ImageDraw.Draw(im)
  for j,col in enumerate(['#24282A','#B77853','#F3EEE5','#415E5B']):d.rounded_rectangle((95+j*270,1250,340+j*270,1510),15,fill=col,outline='#DFD6CA',width=2)
 elif n==12:
  a=Image.open(ROOT/'identity'/'aser-static-01.png');a.thumbnail((330,440));im.paste(a,(455,1150))
 else:
  for j in range(6):
   a=Image.open(ROOT/'video-scenes'/f'scene-{j+1:02d}.png');a.thumbnail((170,310));im.paste(a,(90+j*178,1230))
 im.save(p)
ims=[Image.open(x).convert('RGB') for x in sorted((ROOT/'portfolio-pages').glob('page-*.png'))]
ims[0].save(ROOT/'waqt-portfolio.pdf',save_all=True,append_images=ims[1:],resolution=150)
# final workbook is the recalculated native workbook, not the uncached source
p=ROOT/'model'/'recalculated'/'waqt-campaign-model.xlsx'
if p.exists():shutil.copy(p,ROOT/'waqt-campaign-model.xlsx')
print('Finalized portfolio and recalculated workbook')
