from playwright.sync_api import sync_playwright
import os, json
H='file://'+os.path.abspath('/home/claude/work/tennis/playbook-tennis.html')
OUT='/home/claude/work/ad/cap'; os.makedirs(OUT,exist_ok=True)
FIX = r"""()=>{
 const R=[['Die Waffen-Methode','Die Signature-Methode'],['nach der Waffen-Methode','nach der Signature-Methode'],['Waffen-Methode','Signature-Methode'],['Waffen-Woche','Signature-Woche'],['Waffen-Scouting','Signature-Scouting'],['Punkte mit der Waffe','Punkte mit dem Signature-Schlag'],['Waffe gezielt ausbauen','Signature-Schlag gezielt ausbauen'],['Waffe und Entwicklung','Signature-Schlag & Entwicklung'],['Waffe – darin ist','Signature-Schlag – darin ist'],['Waffe noch offen','Signature-Schlag offen'],['Waffe','Signature-Schlag']];
 const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
 while(n=w.nextNode()){let s=n.nodeValue;if(!/Waffe/.test(s))continue;for(const [a,b] of R)s=s.split(a).join(b);n.nodeValue=s}
 document.querySelectorAll('input[type=date]').forEach(i=>{if(!i.value)return;i.dataset.ov=i.value;const [y,m,d]=i.value.split('-');i.type='text';i.value=d+'.'+m+'.'+y});
 const t=document.getElementById('toast');if(t)t.hidden=true;
}"""
def scroller(pg):
  return pg.evaluate("""()=>{let best=null,h=0;document.querySelectorAll('*').forEach(e=>{const cs=getComputedStyle(e);if(/(auto|scroll)/.test(cs.overflowY)&&e.scrollHeight>e.clientHeight+20&&e.scrollHeight>h){h=e.scrollHeight;best=e.id||e.className}});return [best,h,document.scrollingElement.scrollHeight]}""")
def shot(pg,name,full=False,hide_tabs=False):
  pg.evaluate(FIX); pg.wait_for_timeout(150)
  if hide_tabs: pg.add_style_tag(content='#tabs{display:none!important}')
  pg.screenshot(path=f'{OUT}/{name}.png',full_page=full)
  pg.evaluate("()=>document.querySelectorAll('input[data-ov]').forEach(i=>{i.type='date';i.value=i.dataset.ov;delete i.dataset.ov})")
  if hide_tabs: pg.evaluate("()=>{document.querySelectorAll('style').forEach(s=>{if(s.textContent.includes('#tabs{display:none!important}'))s.remove()})}")
def box(pg,loc):
  b=loc.bounding_box();return [b['x']+b['width']/2,b['y']+b['height']/2]
meta={}
with sync_playwright() as p:
  b=p.chromium.launch(args=['--lang=de-DE'])
  ctx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=3,locale='de-DE')
  pg=ctx.new_page();pg.goto(H);pg.wait_for_timeout(1000)
  pg.get_by_text('Ich bin Trainer').first.click();pg.wait_for_timeout(800)
  pg.get_by_role('button',name='Weiter').click();pg.wait_for_timeout(1500)
  print(pg.evaluate("""()=>{let k=0;for(let i=0;i<localStorage.length;i++){const key=localStorage.key(i);try{const o=JSON.parse(localStorage.getItem(key));if(o&&o.ent){o.ent.pro=true;o.ent.camp=true;localStorage.setItem(key,JSON.stringify(o));k=key}}catch(e){}}return k}"""))
  pg.reload();pg.wait_for_timeout(2600)
  l=pg.get_by_text('Später')
  if l.count(): l.first.click();pg.wait_for_timeout(500)
  shot(pg,'home0')
  meta['home_tap']=box(pg,pg.get_by_text('Saisonplan erstellen').first)
  print('scroller',scroller(pg))
  pg.get_by_text('Saisonplan erstellen').first.click();pg.wait_for_timeout(900)
  # form: deselect Di, Do first
  for d in ['Di','Do']: pg.get_by_role('button',name=d,exact=True).click();pg.wait_for_timeout(200)
  pg.wait_for_timeout(2500)
  shot(pg,'form0')
  taps=[]
  for i,d in enumerate(['Di','Do']):
    loc=pg.get_by_role('button',name=d,exact=True);taps.append(box(pg,loc));loc.click();pg.wait_for_timeout(500);shot(pg,f'form{i+1}')
  meta['form_taps']=taps
  # tall form to show create button
  pg.set_viewport_size({'width':390,'height':1400});pg.wait_for_timeout(400);shot(pg,'formtall',hide_tabs=True)
  meta['form_btn']=box(pg,pg.get_by_role('button',name='Saisonplan erstellen'))
  print('scroller form',scroller(pg))
  pg.get_by_role('button',name='Saisonplan erstellen').click();pg.wait_for_timeout(2600)
  pg.set_viewport_size({'width':390,'height':3400});pg.wait_for_timeout(500)
  print('scroller plan',scroller(pg))
  shot(pg,'plantall',hide_tabs=True)
  pg.set_viewport_size({'width':390,'height':844});pg.wait_for_timeout(300)
  shot(pg,'plan0')
  pg.get_by_role('button',name='Start').last.click();pg.wait_for_timeout(900)
  l=pg.get_by_text('Später');
  if l.count(): l.first.click();pg.wait_for_timeout(500)
  shot(pg,'home1'); meta['home1_tap']=box(pg,pg.get_by_text('Training starten').first)
  pg.get_by_text('Training starten').first.click();pg.wait_for_timeout(1500)
  import time
  t0=time.time()
  for i in range(7):
    while time.time()<t0+i*1.0: time.sleep(0.02)
    pg.evaluate(FIX); pg.screenshot(path=f'{OUT}/live{i}.png')
  shot(pg,'live_fix_dummy')
  pg.get_by_role('button',name='‹ Saison').first.click();pg.wait_for_timeout(600)
  pg.set_viewport_size({'width':390,'height':844})
  # Karten
  pg.get_by_role('button',name='Karten').last.click();pg.wait_for_timeout(1200)
  pg.set_viewport_size({'width':390,'height':3400});pg.wait_for_timeout(500);print('karten',scroller(pg))
  shot(pg,'kartentall',hide_tabs=True)
  pg.set_viewport_size({'width':390,'height':844});pg.wait_for_timeout(300)
  shot(pg,'navbar')  # for nav crop
  pg.get_by_role('button',name='Spieler').last.click();pg.wait_for_timeout(800)
  pg.get_by_text('Beispielgruppe laden').click();pg.wait_for_timeout(1000)
  shot(pg,'spieler')
  meta['lena_tap']=box(pg,pg.get_by_text('Lena').first)
  pg.get_by_text('Lena').first.click();pg.wait_for_timeout(1000)
  ss=pg.query_selector_all('select');ss[0].select_option(label='Vorhand Topspin');pg.wait_for_timeout(400)
  ss=pg.query_selector_all('select');ss[1].select_option(label='Geduld im Ballwechsel');pg.wait_for_timeout(400)
  pg.set_viewport_size({'width':390,'height':1250});pg.wait_for_timeout(400)
  pg.evaluate("()=>{window.scrollTo(0,0);document.querySelectorAll('*').forEach(e=>{if(e.scrollTop)e.scrollTop=0})}");pg.wait_for_timeout(300)
  shot(pg,'lena0',hide_tabs=True)
  rows=pg.evaluate("""()=>{const out=[];document.querySelectorAll('button').forEach((b,i)=>{const r=b.getBoundingClientRect();if(r.width<40&&r.width>15&&r.top>300)out.push([i,r.left+r.width/2,r.top+r.height/2])});return out}""")
  vals=[4,3,3,2,3];tops=sorted(set(round(r[2]) for r in rows));allb=pg.query_selector_all('button');k=0;taps=[]
  for j,t in enumerate(tops[:5]):
    row=sorted([r for r in rows if round(r[2])==t],key=lambda r:r[1])
    if len(row)>=5:
      r=row[vals[j]-1];allb[r[0]].click();pg.wait_for_timeout(300);k+=1;taps.append([r[1],r[2]]);shot(pg,f'lena{k}',hide_tabs=True)
  meta['lena_taps']=taps
  json.dump(meta,open(f'{OUT}/meta.json','w'))
  b.close()
