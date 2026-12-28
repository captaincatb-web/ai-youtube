# 점검용 그림판: 문장마다 가운데·끝 장면. 빨간 구역은 유튜브 버튼과 채널 이름이 덮는 자리. 사용법: python3 sheet.py 편번호 → w/편번호/sheet.jpg
import json,subprocess,sys
from PIL import Image,ImageDraw
e=sys.argv[1];c=json.load(open(f'w/{e}/tl.json'))['cuts'];ts=[]
for x in c:ts+=[round(x['s']+.5*(x['e']-x['s']),2),round(x['e']-.12,2)]
subprocess.run(['python3','rf.py',e,'s',','.join(map(str,ts))],check=True)
r=-(-len(ts)//6);o=Image.new('RGB',(6*336,r*592),'white')
for i in range(len(ts)):
    a=Image.open(f'w/{e}/s_{i:02d}.jpg').convert('RGB');d=ImageDraw.Draw(a,'RGBA')
    for b in ((935,870,1050,1760),(40,1250,935,1900),(40,20,1050,125)):d.rectangle(b,fill=(255,0,0,70))
    o.paste(a.resize((330,587)),(i%6*336,i//6*592))
o.save(f'w/{e}/sheet.jpg',quality=88);print('SHEET',f'w/{e}/sheet.jpg')
