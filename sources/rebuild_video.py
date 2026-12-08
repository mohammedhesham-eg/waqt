from pathlib import Path
import subprocess, sys
ROOT=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
scenes=ROOT/'video-scenes'
clips=[]
for i in range(1,7):
 clip=scenes/f'rebuild-clip-{i:02d}.mp4'
 subprocess.run(['ffmpeg','-y','-loop','1','-i',str(scenes/f'scene-{i:02d}.png'),'-vf',"zoompan=z='min(zoom+0.0003,1.04)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=125:s=1080x1920:fps=25",'-frames:v','125','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-an',str(clip)],check=True)
 clips.append(clip)
concat=scenes/'rebuild-concat.txt'
concat.write_text(''.join("file '"+p.name+"'\n" for p in clips))
subprocess.run(['ffmpeg','-y','-f','concat','-safe','0','-i',str(concat),'-c','copy','-movflags','+faststart',str(ROOT/'waqt-ad-30s-silent.mp4')],check=True)
print('Rebuilt six 5-second silent scenes. Encoding bytes may vary by ffmpeg version.')
