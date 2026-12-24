import sys; sys.path.insert(0,'/home/user/FORPEKUN/cool-christian/brand/source')
from kit import *
ph=lambda n:'file:///tmp/claude-0/s/640462239597/scratchpad/w/b/ph/'+n+'.png'
def pg(n,w,h,body,bg='transparent'): open(f'tx/{n}.html','w').write(f'<style>{FACE}@font-face{{font-family:HG;src:url(file:///tmp/claude-0/s/640462239597/scratchpad/w/b/hg.woff2);font-weight:100 900}}*{{box-sizing:border-box}}body{{margin:0;width:{w}px;height:{h}px;overflow:hidden;position:relative;background:{bg};font-family:HG}}.a{{position:absolute}}.s{{font-family:"TCC Stone";line-height:1.02}}</style>{body}'); print(n,w,h)
pg('bag',1000,1300,crop(1000,1300,LINEN,SUN,RED,1700,760,640))
pg('bagside',400,1300,"",RED)
pg('tagA',640,1040,'<div class=a style="left:70px;top:420px">'+logo(RED,SUN,500)+f'</div><div class=a style="left:70px;bottom:64px;font:600 30px HG;color:{CAVE}">Wear it out loud.</div>',LINEN)
pg('tagB',640,1040,crop(640,1040,CAVE,RED,SUN,1240,650,620))
pg('cardA',1050,600,crop(1050,600,LINEN,SUN,RED,1500,760,330))
pg('cardB',1050,600,f'<div class=a style="left:60px;top:56px">{mark(RED,SUN,150)}</div><div class=a style="left:60px;bottom:52px;color:{CAVE};font:500 34px/1.35 HG"><b style="font-size:44px">Your name</b><br>What you do here<br>hello@yourdomain</div>',LINEN)
pg('board',2600,1100,svg(2600,1100,f'<circle cx="1990" cy="560" r="620" fill="{RED}"/>',bg=SUN)+f'<img class=a src="{ph("cap-bw")}" style="left:1632px;top:-50px;height:1204px;transform:scaleX(-1)"><div class="a s" style="left:100px;top:70px;font-size:285px;line-height:.98;color:{CAVE}">He is<br>not<br>here.</div><div class=a style="left:104px;bottom:62px">{mark(CAVE,RED,180)}</div>')
pg('capd',800,600,f'<div class=a style="left:0;top:33px">{mark(LINEN,SUN,800)}</div>')
pg('teeprint',900,602,mark(RED,SUN,900))
