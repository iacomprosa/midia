"""Capas padrão novo (opção 2: cena). Carrossel 4:5 (420x525 -> 1080x1350) e reel 9:16 (360x640 -> 1080x1920, conteúdo na faixa 3:4 central)."""
import base64, asyncio, sys
from pathlib import Path
from playwright.async_api import async_playwright
K=Path('/home/claude/k'); F=K/'fonts'
b64=lambda p: base64.b64encode(Path(p).read_bytes()).decode()
faces="".join([f"@font-face{{font-family:'Nunito';font-weight:{w};src:url(data:font/woff2;base64,{b64(F/'fontsource-nunito-5.3.0/package/files'/f'nunito-latin-{w}-normal.woff2')})}}" for w in (800,900)]+[f"@font-face{{font-family:'Nunito Sans';font-weight:{w};src:url(data:font/woff2;base64,{b64(F/'fontsource-nunito-sans-5.3.0/package/files'/f'nunito-sans-latin-{w}-normal.woff2')})}}" for w in (600,700)])
TILE="data:image/svg+xml;base64,"+b64(K/'marca/logo_tile.svg'); TRANS="data:image/svg+xml;base64,"+b64(K/'marca/simbolo_transparente.svg')
P,C,CR,N="#0B5E6B","#FF7A66","#FFF7EF","#102B3F"
PIL={"seg":(P,CR,C,TRANS,C),"trad":(C,CR,N,TRANS,N),"medo":(N,CR,C,TRANS,C),"passo":(CR,N,C,TILE,C),"dia":(CR,N,C,TILE,C)}
TAG={"seg":"GOLPE","trad":"PALAVRA NOVA","medo":"SEM MEDO","passo":"PASSO A PASSO","dia":"NO DIA A DIA"}
CSS=f"""{faces}*{{margin:0;padding:0;box-sizing:border-box}}.t{{font-family:'Nunito';font-weight:900}}.b{{font-family:'Nunito Sans'}}"""
def titulo(txt, ac): return txt.replace("*",f'<span style="color:{ac}">',1).replace("*","</span>",1).replace("\n","<br>")
CENAS={
"erro": f'''<div style="width:300px;display:flex;flex-direction:column;gap:12px">
  <div class="b" style="align-self:flex-end;background:#D9F2EE;color:{N};font-size:21px;font-weight:700;padding:12px 16px;border-radius:20px 20px 6px 20px">como fas bolo<br>de fuba<span style="color:{C}">?</span></div>
  <div class="b" style="align-self:flex-start;background:#fff;color:{N};font-size:21px;font-weight:700;padding:12px 16px;border-radius:20px 20px 20px 6px">Claro! Para um bolo<br>de fubá, você vai<br>precisar de...</div><div class="b" style="font-size:10.5px;font-weight:600;color:#FFF7EF;opacity:.6">Conversa ilustrativa, não é print real.</div></div>''',
"lista": f'''<div style="width:270px;background:#fff;border-radius:22px;padding:18px 20px;box-shadow:0 3px 0 rgba(16,43,63,.08)">
  <div class="t" style="font-size:20px;color:{P};margin-bottom:8px">Almoço · 6 pessoas</div>
  <div class="b" style="font-size:21px;font-weight:700;line-height:1.55;color:{N}">✓ Carne para assar<br>✓ Arroz e farofa<br>✓ Tomate e alface<br>✓ Suco e pudim</div></div>''',
"mic": f'''<div style="display:flex;flex-direction:column;align-items:center;gap:16px"><div style="width:150px;height:150px;border-radius:50%;background:rgba(37,179,90,.16);display:flex;align-items:center;justify-content:center"><div style="width:112px;height:112px;border-radius:50%;background:#25B35A;display:flex;align-items:center;justify-content:center"><svg width="58" height="58" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3" fill="#fff"/><path d="M5.5 11a6.5 6.5 0 0013 0M12 17.5V21"/></svg></div></div>
  <div style="display:flex;gap:6px;align-items:center;height:48px">{"".join(f'<i style="display:block;width:7px;height:{h}px;border-radius:4px;background:{P}"></i>' for h in [10,22,36,18,44,28,14,38,24,12,30,16])}</div></div>''',
}
def capa_carrossel(pil, cena, txt, swipe=True):
    bg,tx,ac,logo,chip=PIL[pil]
    sw=f'''<div style="position:absolute;bottom:16px;right:18px;display:flex;align-items:center;gap:7px;background:{C};color:#fff;border-radius:24px;padding:9px 15px 9px 18px;border:3px solid {bg}"><span class="t" style="font-size:17px">Arraste</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></div>''' if swipe else ''
    return f'''<div id="cv" style="width:420px;height:525px;position:relative;overflow:hidden;background:{bg}">
  <div style="position:absolute;top:22px;left:28px;display:flex;align-items:center;gap:9px"><img src="{logo}" style="width:34px;height:34px;border-radius:9px"><span class="b" style="font-size:13px;font-weight:700;letter-spacing:1.5px;color:{CR};background:{chip};border-radius:11px;padding:4px 10px">{TAG[pil]}</span></div>
  <div style="position:absolute;top:84px;left:0;right:0;height:240px;display:flex;align-items:center;justify-content:center">{CENAS[cena]}</div>
  <div class="t" style="position:absolute;left:30px;right:26px;top:338px;font-size:42px;line-height:1.03;letter-spacing:-.9px;color:{tx}">{titulo(txt,ac)}</div>{sw}</div>'''
def capa_reel(pil, cena, txt):
    bg,tx,ac,logo,chip=PIL[pil]
    # faixa 3:4 visível no perfil: y 80..560 (base 360x640)
    return f'''<div id="cv" style="width:360px;height:640px;position:relative;overflow:hidden;background:{bg}">
  <div style="position:absolute;top:96px;left:26px;display:flex;align-items:center;gap:8px"><img src="{logo}" style="width:30px;height:30px;border-radius:8px"><span class="b" style="font-size:12px;font-weight:700;letter-spacing:1.4px;color:{CR};background:{chip};border-radius:10px;padding:3px 9px">{TAG[pil]}</span></div>
  <div style="position:absolute;top:142px;left:0;right:0;height:230px;display:flex;align-items:center;justify-content:center;transform:scale(.9)">{CENAS[cena]}</div>
  <div class="t" style="position:absolute;left:26px;right:22px;top:392px;font-size:40px;line-height:1.03;letter-spacing:-.9px;color:{tx}">{titulo(txt,ac)}</div></div>'''
async def render(html, w, h, out):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=1080/w)
        await pg.set_content(f"<html><head><style>{CSS}body{{margin:0}}</style></head><body>{html}</body></html>"); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
        await pg.screenshot(path=out, clip={'x':0,'y':0,'width':w,'height':h}); await b.close()
jobs=[(capa_carrossel("medo","erro","Perguntei errado.\n*Estraguei algo?*"),420,525,"c2_capa.png"),
      (capa_reel("dia","lista","Essa lista?\n*A IA fez.*"),360,640,"reel3_capa.png"),
      (capa_reel("passo","mic","Não digite.\n*Fale.*"),360,640,"reel1_capa.png")]
async def main():
    for h,w,hh,o in jobs: await render(h,w,hh,o)
asyncio.run(main())
