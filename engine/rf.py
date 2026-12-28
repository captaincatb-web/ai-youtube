import sys,subprocess,os,base64
from playwright.sync_api import sync_playwright as P
EP=sys.argv[1];m=sys.argv[2]
with P() as p:
 b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda e:print('CON',e.text[:300]) if e.type=='error' else 0)
 g.goto('http://127.0.0.1:8141/film.html#'+EP);end=g.evaluate('init()');g.evaluate('F(8)');g.wait_for_timeout(300)
 S=lambda t:base64.b64decode(g.evaluate(f"(F({t}),document.getElementById('c').toDataURL('image/jpeg',.93).slice(23))"))
 if m=='s':
  for i,t in enumerate(sys.argv[3].split(',')):open(f'w/{EP}/s_{i:02d}.jpg','wb').write(S(float(t)))
 else:
  a,z=int(sys.argv[3]),int(sys.argv[4])
  f=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -framerate 30 -c:v mjpeg -i - -vf scale=in_range=pc:in_color_matrix=bt601:out_range=tv:out_color_matrix=bt709,format=yuv420p -c:v libx264 -crf 18 -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 w/{EP}/{m}.tmp.mp4'.split(),stdin=subprocess.PIPE)
  for i in range(a,z):f.stdin.write(S(i/30))
  f.stdin.close();assert f.wait()==0;os.rename(f'w/{EP}/{m}.tmp.mp4',f'w/{EP}/{m}.mp4')
