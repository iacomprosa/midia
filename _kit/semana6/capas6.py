import sys, asyncio; sys.path.insert(0,'/home/claude/k/produtor')
from capas_lib import *
STAR='<svg width="30" height="30" viewBox="0 0 24 24"><path d="M12 2l2.6 6.9L22 9.3l-5.8 4.6L18.2 21 12 17l-6.2 4 2-7.1L2 9.3l7.4-.4z" fill="#FF7A66"/></svg>'
CENAS.update({
"prompt": f'''<div style="display:flex;flex-direction:column;gap:12px;width:280px">
 <div class="t" style="align-self:center;font-size:26px;color:{N};background:#FFF7EF;border-radius:14px;padding:4px 14px;transform:rotate(-3deg)">prompt = pedido</div>
 <div class="b" style="align-self:flex-end;background:#D9F2EE;color:{N};font-size:18px;font-weight:700;padding:9px 13px;border-radius:18px 18px 5px 18px">Receita de bolo simples,<br>para 6 pessoas.</div>
 <div class="b" style="align-self:flex-start;background:#fff;color:{N};font-size:18px;font-weight:700;padding:9px 13px;border-radius:18px 18px 18px 5px;display:flex;gap:8px;align-items:center">{STAR}Claro! Bolo de fubá...</div></div>''',
"pergunta": f'''<div style="position:relative;width:200px;height:220px;display:flex;align-items:center;justify-content:center">
 <div class="t" style="font-size:170px;line-height:1;color:#FFF7EF">?</div>
 <div class="b" style="position:absolute;top:10px;right:-50px;background:#fff;color:{N};font-size:16px;font-weight:700;padding:7px 11px;border-radius:14px 14px 14px 4px">Boa pergunta!</div>
 <div class="b" style="position:absolute;bottom:14px;left:-50px;background:#D9F2EE;color:{N};font-size:16px;font-weight:700;padding:7px 11px;border-radius:14px 14px 4px 14px">É pergunta boba?</div></div>''',
"resumo": f'''<div style="display:flex;align-items:center;gap:14px">
 <div style="width:130px;background:#fff;box-shadow:0 3px 0 rgba(16,43,63,.1);border-radius:16px 16px 16px 4px;padding:12px;display:flex;flex-direction:column;gap:6px">{''.join('<div style="height:7px;border-radius:4px;background:#C9D3D9;width:%d%%"></div>'%w for w in (100,92,100,85,96,100,88,94,100,70))}</div>
 <svg width="40" height="40" viewBox="0 0 48 48" fill="none" stroke="#FF7A66" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M8 24h30M28 14l10 10-10 10"/></svg>
 <div style="width:120px;background:#fff;box-shadow:0 3px 0 rgba(16,43,63,.1);border-radius:16px 16px 16px 4px;padding:12px;display:flex;flex-direction:column;gap:8px">{''.join('<div style="display:flex;gap:6px;align-items:center"><i style="width:8px;height:8px;border-radius:50%%;background:{C};display:block"></i><div style="height:7px;border-radius:4px;background:{N};width:%dpx"></div></div>'.replace('{C}',C).replace('{N}',N)%w for w in (70,56,64))}</div></div>''',
"central": f'''<div style="position:relative;width:180px;height:240px;background:{N};border-radius:26px;border:6px solid #FFF7EF;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px">
 <div class="b" style="color:#FFF7EF;font-size:15px;font-weight:700;opacity:.8">Chamada recebida</div>
 <div class="t" style="color:#fff;font-size:30px">Banco</div>
 <div class="b" style="background:#FFF7EF;color:{N};font-size:15px;font-weight:700;padding:7px 11px;border-radius:14px 14px 14px 4px">Diga o código<br>que chegou.</div>
 <div class="t" style="position:absolute;top:196px;left:-30px;font-size:34px;color:{C};border:5px solid {C};border-radius:10px;padding:0 10px;transform:rotate(-14deg);background:rgba(11,94,107,.9)">GOLPE</div></div>''',
"sobras": f'''<div style="display:flex;flex-direction:column;align-items:center;gap:12px">
 <div style="display:flex;gap:10px;align-items:flex-end">
  <div style="width:84px;height:62px;background:#fff;box-shadow:0 3px 0 rgba(16,43,63,.1);border-radius:10px 10px 18px 18px;border-top:10px solid {C};display:flex;align-items:center;justify-content:center" class="t"><span style="font-size:14px;color:{N}">arroz</span></div>
  <div style="width:84px;height:74px;background:#fff;box-shadow:0 3px 0 rgba(16,43,63,.1);border-radius:10px 10px 18px 18px;border-top:10px solid {N};display:flex;align-items:center;justify-content:center" class="t"><span style="font-size:14px;color:{N}">frango</span></div>
  <div style="width:84px;height:56px;background:#fff;box-shadow:0 3px 0 rgba(16,43,63,.1);border-radius:10px 10px 18px 18px;border-top:10px solid #F2C14E;display:flex;align-items:center;justify-content:center" class="t"><span style="font-size:14px;color:{N}">farofa</span></div></div>
 <div class="b" style="background:#fff;color:{N};font-size:18px;font-weight:700;padding:9px 13px;border-radius:18px 18px 18px 5px;box-shadow:0 3px 0 rgba(16,43,63,.1);display:flex;gap:8px;align-items:center">{STAR}3 receitas com isso</div></div>''',
})
def story(capa_png):
    import base64
    im="data:image/png;base64,"+base64.b64encode(open(capa_png,'rb').read()).decode()
    return f'''<div id="cv" style="width:360px;height:640px;position:relative;overflow:hidden;background:{P}">
 <div class="t" style="position:absolute;top:70px;left:0;right:0;text-align:center;font-size:36px;line-height:1.05;color:#fff">Post novo<br><span style="color:{C}">no perfil</span></div>
 <img src="{im}" style="position:absolute;top:162px;left:36px;width:288px;height:360px;border-radius:14px;box-shadow:0 8px 24px rgba(0,0,0,.25)">
 <div class="t" style="position:absolute;top:545px;left:0;right:0;text-align:center;font-size:19px;color:#fff">Toque no nosso nome e veja.</div></div>'''
async def main():
    jobs=[(capa_carrossel("trad","prompt","Prompt?\n*É o seu pedido.*"),420,525,"out_c1/c1_01.png"),
          (capa_carrossel("medo","pergunta","Vergonha de\n*perguntar?*"),420,525,"out_c2/c2_01.png"),
          (capa_reel("passo","resumo","Mensagem comprida?\n*Peça um resumo.*"),360,640,"r1_capa.png"),
          (capa_reel("seg","central","Banco pediu\n*código?*"),360,640,"r2_capa.png"),
          (capa_reel("dia","sobras","Sobrou comida\n*da ceia?*"),360,640,"r3_capa.png")]
    for h,w,hh,o in jobs: await render(h,w,hh,o)
    for c in ("c1","c2"): await render(story(f"out_{c}/{c}_01.png"),360,640,f"out_{c}/{c}_story.png")
asyncio.run(main())
