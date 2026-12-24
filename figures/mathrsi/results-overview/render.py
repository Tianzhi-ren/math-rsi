from pathlib import Path
from html import escape
import json
P=Path(__file__).parent
D=json.loads((P/'data.json').read_text())
COL=['#4C5BD4','#0E9384','#D9822B','#D9467A','#0EA5E9','#65A30D','#7C3AED']
def render(lang):
 z=lang=='zh'; a=[]
 def t(x,y,s,size=17,color='#3D4655',weight=400,anchor='start'):
  a.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(s))}</text>')
 def line(x,y,X,Y,c='#D3D8E0',w=1):a.append(f'<line x1="{x}" y1="{y}" x2="{X}" y2="{Y}" stroke="{c}" stroke-width="{w}"/>')
 def rect(x,y,w,h,c):a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c}"/>')
 for i,key in enumerate(['pb','ecc','dd','e86','q6','he','ajt']):
  x=32+(i%2)*450;y=32+(i//2)*300;c=COL[i]
  t(x,y+21,D[key]['name'][lang],22,c,650)
  if key=='pb':
   t(x,y+50,'逐点 + 统一下界' if z else 'Pointwise + uniform bounds',18,'#0B1220',550)
   line(x+20,y+167,x+386,y+167)
   for j,g in enumerate(D[key]['gains']):
    bx=x+30+j*46;h=g*2.2;rect(bx,y+167-h,20,h,c);t(bx+10,y+159-h,'+'+str(g),15,c,600,'middle');t(bx+10,y+190,str(5+j),15,anchor='middle')
   t(x,y+218,'k = 5–12 · '+('相对指定参考界的增益' if z else 'gains over stated references'),16)
   t(x,y+246,'统一定理：所有 k ≥ 12' if z else 'Uniform theorem: every k ≥ 12',18,c,550)
  elif key=='ecc':
   e=D[key]['current'];counts=e['counts']
   t(x,y+50,'12 月报告 · 251 项下界改进' if z else 'December report · 251 improved lower bounds',18,'#0B1220',550)
   t(x,y+89,'构造下界' if z else 'Constructive lower bounds',17,'#3D4655',550)
   t(x+380,y+91,D[key]['december']['lower'],30,c,650,'end')
   line(x,y+109,x+390,y+109,'#E4E7EC')
   t(x,y+143,'已确立的上界改进' if z else 'Established upper updates',17,'#3D4655',550)
   t(x+380,y+145,counts['established_upper'],30,c,650,'end')
   t(x,y+176,'另有 2 个暂定上界 · 待来源方验收' if z else '+ 2 provisional upper updates · source-pending',16,'#667085')
   t(x,y+215,'13 个已确认精确值 + 2 个待验收' if z else '13 confirmed exact values + 2 pending',17,c,600)
   t(x,y+244,'191 项独立 + 60 项条件核验' if z else '191 standalone + 60 conditional lower bounds',15)
   t(x,y+265,'上界侧保留 v8 的独立账本' if z else 'Upper bounds retain the v8 ledger',14,'#667085')
  elif key=='dd':
   t(x,y+50,'各组参数下的最佳构造' if z else 'Our best constructions by setting',18,'#0B1220',550)
   for j,r in enumerate(D[key]['settings']):
    yy=y+86+j*34;t(x,yy,r['parameter'],18);t(x+370,yy,f"{r['vertices']:,}",25,c,650,'end')
   t(x,y+256,'12 项后续构造 · 完整参数见索引' if z else '12 follow-ups · all settings in the case index',16)
  elif key=='e86':
   t(x,y+50,'无四圈超立方体的有限维与渐近界' if z else 'Finite & asymptotic C₄-free cube bounds',17,'#0B1220',550)
   t(x,y+84,'Q₇: 304',18,'#0B1220',600);t(x+112,y+84,'304 精确值 · 论文已公开' if z else 'Exact 304 · public preprint',14,'#667085')
   t(x,y+114,'Q₈: 682–683',18,'#0B1220',600);t(x+138,y+114,'682 仍开放 · 暂定审查' if z else '≤682 open · audit provisional',14,'#667085')
   t(x,y+148,'Q∞: 0.60318 → ≤ 0.5912405943',20,c,650)
   X=lambda v:x+20+(v-.5)/.11*360
   line(X(.5),y+194,X(.61),y+194,'#667085',2)
   for v in [.5,.5912405943,.60318]:
    xx=X(v);line(xx,y+186,xx,y+202,c,2)
   t(X(.5),y+222,'0.5',15,anchor='middle');t(X(.5912405943),y+179,'T3/T4',14,c,600,'end');t(X(.60318)+4,y+222,'参考' if z else 'prior',15,anchor='middle')
   t(x,y+254,'T4 ≤ 0.5912405942 · 猜想值 1/2 开放' if z else 'T4 ≤ 0.5912405942 · Conjecture 1/2 open',15)
  elif key=='q6':
   t(x,y+52,'Q₇ · 任意匹配' if z else 'Q₇ · every matching',23,'#0B1220',600)
   t(x,y+82,'均可扩展为保留原边的 Hamilton 圈' if z else 'extends to a Hamilton cycle, keeping every edge',17,c,600)
   t(x,y+117,'128 个顶点 · 空匹配至完美匹配' if z else '128 vertices · empty to perfect matchings',17)
   t(x,y+153,'极大匹配最小值恰为 47' if z else 'Maximal-matching minimum: exactly 47',18,c,650)
   t(x,y+183,'12 月报告 · 待外部同行评议' if z else 'December report · peer review pending',16)
   t(x,y+221,'保留 Q₆ 全称定理' if z else 'Universal Q₆ theorem retained',18,c,550)
   t(x,y+256,'至多六方向提升：指定端点 P₆ + 引用结果' if z else '≤6 directions via endpoint P₆ + imports',15)
  elif key=='he':
   t(x,y+50,'平面凸多边形强迫阈值' if z else 'Planar convex-polygon thresholds',17,'#0B1220',550)
   for j,(m,n) in enumerate([(7,77),(8,294),(9,1100),(10,3980)]):
    yy=y+87+j*40;t(x,yy,f'ES({m})',18);t(x+375,yy,f'≤ {n:,}',24,c,650,'end')
   t(x,y+254,'工作稿 · 待独立数学审阅' if z else 'Working manuscripts · review pending',16)
  else:
   t(x,y+50,'五元域 9 → 13 维' if z else 'F₅ dimensions 9 → 13',22,c,650)
   t(x,y+92,'全部素域 p ≥ 5 · n ≤ 13' if z else 'All prime fields p ≥ 5 · n ≤ 13',18,'#0B1220',550)
   t(x,y+132,'完整 Lean ≤ 12' if z else 'Full Lean ≤ 12',21,c,650)
   t(x,y+166,'13 维证书以书面无重量七引理为前提' if z else 'At 13: certificate conditional on a written lemma',15)
   t(x,y+205,'五元域一般 14 维仍开放' if z else 'General F₅ dimension 14 remains open',17)
  if i<6:line(x,y+280,x+398,y+280,'#E4E7EC')
 return '<svg xmlns="http://www.w3.org/2000/svg" width="900" height="1234" viewBox="0 0 900 1234" role="img"><title>'+('MathRSI 七个数学案例' if z else 'MathRSI results across seven cases')+'</title><rect width="900" height="1234" fill="white"/><g font-family="Arial, PingFang SC, Microsoft YaHei, sans-serif">'+''.join(a)+'</g></svg>'
if __name__=='__main__':
 import argparse
 parser=argparse.ArgumentParser(description='Generate bilingual SVG overviews; optionally render PNG previews.')
 parser.add_argument('--png',action='store_true',help='Also export PNGs using Playwright Chromium')
 args=parser.parse_args()
 for lang in ['en','zh']:
  (P/f'results-overview.{lang}.svg').write_text(render(lang))
 if args.png:
  from playwright.sync_api import sync_playwright
  with sync_playwright() as p:
   browser=p.chromium.launch()
   for lang in ['en','zh']:
    page=browser.new_page(viewport={'width':900,'height':1234},device_scale_factor=1)
    page.goto((P/f'results-overview.{lang}.svg').resolve().as_uri());page.screenshot(path=str(P/f'results-overview.{lang}.png'));page.close()
   browser.close()
