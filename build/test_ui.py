import os
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
from playwright.sync_api import sync_playwright
import json
errs=[]
os.makedirs(os.path.join(R,'dist','shots'), exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page(viewport={'width':1400,'height':900})
    pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
    pg.on('pageerror',lambda e: errs.append(str(e)))
    pg.goto('file://'+os.path.join(R,'dist','TE_Agent.html')); pg.wait_for_timeout(800)
    pg.screenshot(path=os.path.join(R,'dist','shots','s1_wizard.png'))
    # golden Q1: kit for 1-1564514-1 at chassis 140C wire 1.0 ins 1.9
    res=pg.evaluate("""()=>{APP={zone:'chassis',tmax:'140',diesel:false,wire:{'1.5K':'1.0','2.8':'1.0'},ins:{'1.5K':'1.9'},panel:''};
      const L=kitData('1-1564514-1');return {secs:[...new Set(L.map(x=>x.sec))],pns:L.map(x=>x.n),ap:apCheck('1-1564514-1').map(a=>a.id)}}""")
    print(json.dumps(res)[:1500])
    # golden Q2: engine + group E 4pos 6.3 -> blocked
    print(pg.evaluate("()=>{APP.zone='engine';return apCheck('1-1564330-1').map(a=>a.id)}"))
    # golden Q3: diesel + flanged
    print(pg.evaluate("()=>{APP={zone:'chassis',tmax:'100',diesel:true,wire:{},ins:{},panel:'3'};return [apCheck('1-1564518-1').map(a=>a.id), kitData('1-1564518-1').filter(x=>x.sec==='Fixing slide').map(x=>x.n)]}"))
    # rules for a terminal: which housings accept 1241380
    print(pg.evaluate("()=>ruleRel('1241380').length"))
    r10=pg.evaluate("()=>{APP={zone:'chassis',tmax:'140',diesel:false,wire:{'1.5K':'1.5'},ins:{},panel:'3.5'};const k=kitData('1-1564518-1');return [apCheck('1-1564518-1').map(a=>a.id), k.filter(x=>x.sec==='Fixing slide').map(x=>x.n+':'+x.c), k.filter(x=>x.sec==='Mates with').map(x=>x.n+':'+x.c)]}")
    print('D10', r10); assert 'TAB16-T' in r10[0] and r10[1]==['1564562-6:STATED'] and '1-1564514-1:DRAWING' in r10[2]
    r11=pg.evaluate("()=>{APP={zone:'',tmax:'',diesel:false,wire:{},ins:{},panel:''};const k=kitData('1-1564514-1');return [k.filter(x=>x.sec.startsWith('Backshells')).map(x=>x.n+':'+x.c), kitData('2-2366768-1').filter(x=>x.sec==='Mates with').map(x=>x.n), kitData('2-2366768-1').filter(x=>x.sec.startsWith('Backshells')||x.sec==='Protection cap').length]}")  # MCONUI
    print('D11', r11); assert '1563110-1:STATED' in r11[0] and r11[1]==['2-2430011-1'] and r11[2]==0
    pg.evaluate("()=>{TAB='parts';QV='2369516';render()}"); pg.wait_for_timeout(300); pg.screenshot(path=os.path.join(R,'dist','shots','s7_d11.png'))
    pg.evaluate("()=>kit('1-1564518-1')"); pg.wait_for_timeout(300); pg.screenshot(path=os.path.join(R,'dist','shots','s6_d10kit.png'), full_page=False)
    pg.evaluate("()=>{APP={zone:'chassis',tmax:'140',diesel:false,wire:{'1.5K':'1.0','2.8':'1.0'},ins:{'1.5K':'1.9'},panel:''};kit('1-1564514-1')}"); pg.wait_for_timeout(300)
    pg.screenshot(path=os.path.join(R,'dist','shots','s2_kit.png'))
    pg.evaluate("()=>openP('964972-1')"); pg.wait_for_timeout(300); pg.screenshot(path=os.path.join(R,'dist','shots','s3_part.png'))
    pg.evaluate("()=>{closeP();TAB='all';QV='DT06-12S';render()}"); pg.wait_for_timeout(300); pg.screenshot(path=os.path.join(R,'dist','shots','s4_all.png'))
    m=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    m.goto('file://'+os.path.join(R,'dist','TE_Agent.html')); m.wait_for_timeout(800); m.screenshot(path=os.path.join(R,'dist','shots','s5_phone.png'))
    b.close()
print('ERRORS',errs)
