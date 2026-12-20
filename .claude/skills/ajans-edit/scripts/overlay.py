#!/usr/bin/env python3
"""Native görünümlü overlay şablonları -> saydam PNG.
Kullanım: python3 overlay.py <şablon> out.png key=val ... [scale=2]
Şablonlar: loc, notif, alert, hl, achv, stamp, gta, wa, poll, question, price
Örnek: python3 overlay.py notif n.png app="Kebapçı Kemal" title="Siparişin hazır 🔥" body="Adana dürüm ocaktan yeni çıktı"
       python3 overlay.py hl h.png text="bu pideyi|20 yıldır böyle yapıyoruz"   ( | = yeni satır )
Videoya bindir (pop-in 0.25sn, t=A..B):
  [1:v]format=rgba,scale=w='iw*if(lt(t,A),1,min(1,0.6+0.4*(t-A)/0.25))':h=-1:eval=frame[o];
  [0:v][o]overlay=x=(W-w)/2:y=300:enable='between(t,A,B)'
"""
import sys, os, subprocess, tempfile, html as H
F = '/home/user/Mun/.claude/skills/ajans-edit/fonts/lib'
FF = '/home/user/Mun/.claude/skills/ajans-edit/fonts'
args = dict(a.split('=', 1) for a in sys.argv[3:])
tpl, out = sys.argv[1], os.path.abspath(sys.argv[2])
scale = float(args.pop('scale', 1))
e = lambda k, d='': H.escape(args.get(k, d)).replace('|', '<br>')
acc = args.get('color', '#C8161D')

T = {}
T['loc'] = lambda: f'''<div style="transform:rotate({args.get('rot','-4')}deg);background:#fff;border-radius:18px;padding:16px 28px;box-shadow:0 6px 18px rgba(0,0,0,.25);font-weight:800;font-size:46px">
<span style="background:linear-gradient(90deg,#8a3ab9,#e95950,#fccc63);-webkit-background-clip:text;color:transparent">📍 {e('text','MEKAN ADI').upper()}</span></div>'''
T['notif'] = lambda: f'''<div style="width:900px;background:rgba(245,245,245,.92);border-radius:40px;padding:26px 30px;display:flex;gap:24px;align-items:center;box-shadow:0 10px 40px rgba(0,0,0,.25)">
<div style="width:92px;height:92px;border-radius:22px;background:{acc};flex:none;display:flex;align-items:center;justify-content:center;font-size:52px">{e('icon','🍽️')}</div>
<div style="flex:1;min-width:0"><div style="display:flex;justify-content:space-between;font-size:27px;color:#666"><span style="font-weight:600;color:#222">{e('app','Mekan')}</span><span>{e('time','şimdi')}</span></div>
<div style="font-size:33px;font-weight:700;color:#000;margin-top:4px">{e('title','Başlık')}</div>
<div style="font-size:31px;color:#222;margin-top:2px;line-height:1.3">{e('body','')}</div></div></div>'''
T['alert'] = lambda: f'''<div style="width:600px;background:rgba(242,242,247,.95);border-radius:30px;overflow:hidden;color:#000;text-align:center;box-shadow:0 10px 40px rgba(0,0,0,.25)">
<div style="padding:32px 36px 26px"><div style="font-weight:700;font-size:35px">{e('title','Uyarı')}</div>
<div style="font-size:28px;margin-top:8px;line-height:1.3">{e('body','')}</div></div>
<div style="display:flex;border-top:1.5px solid rgba(60,60,67,.29);font-size:32px;color:#007AFF">
<div style="flex:1;padding:20px 0;border-right:1.5px solid rgba(60,60,67,.29)">{e('b1','Vazgeç')}</div><div style="flex:1;padding:20px 0;font-weight:600">{e('b2','Tamam')}</div></div></div>'''
T['hl'] = lambda: f'''<div style="font-weight:800;font-size:{args.get('size','52')}px;line-height:1.45;text-align:center">{'<br>'.join(f'<span style="background:{args.get("bg","#fff")};color:{args.get("fg","#111")};padding:4px 20px;border-radius:12px">{H.escape(s)}</span>' for s in args.get('text','yazı').split('|'))}</div>'''
T['achv'] = lambda: f'''<div style="display:flex;align-items:center;background:#1c1c1c;border-radius:80px;padding:12px 44px 12px 12px;box-shadow:0 8px 24px rgba(0,0,0,.4);color:#fff">
<div style="width:104px;height:104px;border-radius:50%;background:#107C10;display:flex;align-items:center;justify-content:center;font-size:56px">{e('icon','🏆')}</div>
<div style="margin-left:24px"><div style="font-size:26px;font-weight:500;color:#cfcfcf">{e('top','Başarım kazanıldı')}</div><div style="font-size:36px;font-weight:700;margin-top:2px">{e('text','100 G – Başarım')}</div></div></div>'''
T['stamp'] = lambda: f'''<div style="padding:40px"><div style="transform:rotate({args.get('rot','-9')}deg);border:12px solid {acc};padding:4px"><div style="border:4px solid {acc};padding:2px 40px;font-family:OS;font-size:{args.get('size','120')}px;letter-spacing:6px;color:{acc};line-height:1.1">{e('text','ONAYLI').upper()}</div></div></div>'''
T['gta'] = lambda: f'''<div style="background:rgba(0,0,0,.78);width:620px;padding:24px 28px;color:#fff;font-weight:600;font-size:34px;line-height:1.38">{args.get('text','Yeni görev: <span style="color:#7BD96B">karnını doyur</span>.')}</div>'''
T['wa'] = lambda: f'''<div style="width:820px;font-size:34px">{''.join(
    (f'<div style="display:flex;justify-content:flex-end;margin:10px 0"><div style="background:#D9FDD3;color:#111;padding:16px 22px;border-radius:22px 22px 6px 22px;max-width:640px;box-shadow:0 2px 6px rgba(0,0,0,.2)">{H.escape(m[1:])} <span style="font-size:22px;color:#667">{args.get("time","21:04")} ✓✓</span></div></div>'
     if m.startswith('>') else
     f'<div style="display:flex;margin:10px 0"><div style="background:#fff;color:#111;padding:16px 22px;border-radius:22px 22px 22px 6px;max-width:640px;box-shadow:0 2px 6px rgba(0,0,0,.2)">{H.escape(m)} <span style="font-size:22px;color:#667">{args.get("time","21:04")}</span></div></div>')
    for m in args.get('msgs', 'abi açık mısınız|>açığız gel').split('|'))}</div>'''
T['poll'] = lambda: f'''<div style="width:640px;background:#fff;border-radius:30px;padding:30px;box-shadow:0 8px 30px rgba(0,0,0,.25);text-align:center">
<div style="font-size:38px;font-weight:800;color:#111;margin-bottom:22px">{e('q','Hangisi?')}</div>
<div style="display:flex;border-radius:18px;overflow:hidden;font-size:34px;font-weight:700">
<div style="flex:1;padding:22px;background:linear-gradient(90deg,#8a3ab9,#e95950);color:#fff">{e('a','A')}</div><div style="flex:1;padding:22px;background:#efefef;color:#111">{e('b','B')}</div></div></div>'''
T['question'] = lambda: f'''<div style="width:620px;border-radius:30px;overflow:hidden;box-shadow:0 8px 30px rgba(0,0,0,.25);text-align:center">
<div style="background:{acc};color:#fff;font-size:36px;font-weight:700;padding:26px 30px">{e('q','Bize bir soru sor')}</div>
<div style="background:#fff;color:#111;font-size:32px;padding:26px 30px">{e('a','') or '<span style="color:#999">Bir şey yaz...</span>'}</div></div>'''
T['price'] = lambda: f'''<div style="padding:30px"><div style="transform:rotate({args.get('rot','6')}deg);background:#FFD400;color:#111;padding:14px 34px 18px;box-shadow:0 8px 20px rgba(0,0,0,.35);text-align:center;border-radius:4px">
<div style="font-size:30px;font-weight:700">{e('top','')}</div><div style="font-family:AN;font-size:110px;line-height:1">{e('text','250₺')}</div></div></div>'''

if tpl not in T: sys.exit('şablon yok: ' + ', '.join(T))
page = f'''<!doctype html><html><head><meta charset=utf-8><style>
@font-face{{font-family:AN;src:url({FF}/Anton.ttf)}}@font-face{{font-family:OS;src:url({F}/oswald-700.ttf)}}
*{{margin:0;box-sizing:border-box}}body{{background:transparent;font-family:Inter,'Noto Color Emoji',sans-serif}}#t{{display:inline-block;padding:30px}}
</style></head><body><div id=t>{T[tpl]()}</div></body></html>'''
d = tempfile.mkdtemp()
open(f'{d}/p.html', 'w').write(page)
js = f'''const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1400,height:1400}},deviceScaleFactor:{scale}}});
await p.goto('file://{d}/p.html');await p.waitForTimeout(300);await p.locator('#t').screenshot({{path:{out!r},omitBackground:true}});await b.close()}})();'''
open(f'{d}/s.js', 'w').write(js)
subprocess.run(['node', f'{d}/s.js'], check=True, cwd=d, env={**os.environ, 'NODE_PATH': subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()})
print(out)
