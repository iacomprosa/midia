import sys, asyncio; sys.path.insert(0,'/home/claude/k/produtor')
from capas_lib import *
STAR='<svg width="30" height="30" viewBox="0 0 24 24"><path d="M12 2l2.6 6.9L22 9.3l-5.8 4.6L18.2 21 12 17l-6.2 4 2-7.1L2 9.3l7.4-.4z" fill="#FF7A66"/></svg>'
BOT=f'<svg width="120" height="120" viewBox="0 0 48 48"><rect x="8" y="14" width="32" height="24" rx="8" fill="#FFF7EF"/><circle cx="18" cy="26" r="3.5" fill="{N}"/><circle cx="30" cy="26" r="3.5" fill="{N}"/><path d="M19 32h10" stroke="{N}" stroke-width="2.5" stroke-linecap="round"/><path d="M24 14V8" stroke="#FFF7EF" stroke-width="3"/><circle cx="24" cy="7" r="3" fill="{N}"/><rect x="3" y="22" width="5" height="9" rx="2" fill="#FFF7EF"/><rect x="40" y="22" width="5" height="9" rx="2" fill="#FFF7EF"/></svg>'
CENAS.update({
"chatbot": f'''<div style="display:flex;align-items:center;gap:14px">{BOT}<div style="display:flex;flex-direction:column;gap:10px">
 <div class="b" style="background:#FFF7EF;color:{N};font-size:19px;font-weight:700;padding:9px 13px;border-radius:18px 18px 18px 5px">Olá! Posso<br>ajudar?</div>
 <div class="t" style="font-size:22px;color:{N};background:#FFF7EF;border-radius:14px;padding:4px 12px;transform:rotate(-4deg);align-self:flex-start">chat + bot</div></div></div>''',
"semmedo": f'''<div style="position:relative;width:170px;height:230px;background:#FFF7EF;border-radius:28px;border:8px solid {P};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px">
 <div class="b" style="align-self:flex-end;margin-right:12px;background:#D9F2EE;color:{N};font-size:15px;font-weight:700;padding:6px 10px;border-radius:14px 14px 4px 14px">Opa, errei!</div>
 <div class="b" style="align-self:flex-start;margin-left:12px;background:#fff;color:{N};font-size:15px;font-weight:700;padding:6px 10px;border-radius:14px 14px 14px 4px">Sem problema!</div>
 <svg width="64" height="64" viewBox="0 0 48 48" fill="none" stroke="{C}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><circle cx="24" cy="24" r="18"/><path d="M15 25l6 6 12-13"/></svg></div>''',
"simples": f'''<div style="display:flex;flex-direction:column;gap:12px;width:280px">
 <div class="b" style="align-self:flex-start;background:#fff;color:{N};font-size:16px;font-weight:700;padding:10px 13px;border-radius:18px 18px 18px 5px;line-height:1.35;opacity:.55"><s>Armazenamento remoto em servidores sincronizados...</s></div>
 <div class="b" style="align-self:flex-end;background:#D9F2EE;color:{N};font-size:18px;font-weight:700;padding:9px 13px;border-radius:18px 18px 5px 18px">Explique mais simples</div>
 <div class="b" style="align-self:flex-start;background:#fff;color:{N};font-size:18px;font-weight:700;padding:9px 13px;border-radius:18px 18px 18px 5px;display:flex;gap:8px;align-items:center">{STAR}Guardar fotos fora<br>do celular.</div></div>''',
"amor": f'''<div style="position:relative;width:180px;height:240px;background:{N};border-radius:26px;border:6px solid #FFF7EF;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px">
 <svg width="70" height="70" viewBox="0 0 48 48"><path d="M24 39S8 29 8 18a8 8 0 0 1 16-3 8 8 0 0 1 16 3c0 11-16 21-16 21z" fill="{C}"/></svg>
 <div class="b" style="background:#FFF7EF;color:{N};font-size:16px;font-weight:700;padding:8px 12px;border-radius:16px 16px 16px 4px">Me empresta<br>R$ 500?</div>
 <div class="t" style="position:absolute;top:200px;left:-30px;font-size:34px;color:{C};border:5px solid {C};border-radius:10px;padding:0 10px;transform:rotate(-14deg);background:rgba(11,94,107,.88)">GOLPE</div></div>''',
"brincadeira": f'''<div style="width:270px;background:#fff;border-radius:22px;padding:18px 20px;box-shadow:0 3px 0 rgba(16,43,63,.08)">
 <div class="t" style="font-size:19px;color:{P};margin-bottom:10px;display:flex;align-items:center;gap:8px">{STAR} Ideias da IA</div>
 <div class="b" style="font-size:19px;font-weight:700;line-height:1.55;color:{N}">1. Mímica de filmes<br>2. Adivinhe o som<br>3. <span style="color:{C}">Quem sou eu?</span></div></div>''',
})
def story(capa_png):
    import base64
    im="data:image/png;base64,"+base64.b64encode(open(capa_png,'rb').read()).decode()
    return f'''<div id="cv" style="width:360px;height:640px;position:relative;overflow:hidden;background:{P}">
 <div class="t" style="position:absolute;top:70px;left:0;right:0;text-align:center;font-size:36px;line-height:1.05;color:#fff">Post novo<br><span style="color:{C}">no perfil</span></div>
 <img src="{im}" style="position:absolute;top:162px;left:36px;width:288px;height:360px;border-radius:14px;box-shadow:0 8px 24px rgba(0,0,0,.25)">
 <div class="t" style="position:absolute;top:545px;left:0;right:0;text-align:center;font-size:19px;color:#fff">Toque no nosso nome e veja.</div></div>'''
async def main():
    jobs=[(capa_carrossel("trad","chatbot","Chatbot?\n*Robô de conversa.*"),420,525,"out_c1/c1_01.png"),
          (capa_carrossel("medo","semmedo","Medo de\n*apertar errado?*"),420,525,"out_c2/c2_01.png"),
          (capa_reel("passo","simples","Não entendeu?\n*Peça mais simples.*"),360,640,"r1_capa.png"),
          (capa_reel("seg","amor","Amor pediu\n*dinheiro?*"),360,640,"r2_capa.png"),
          (capa_reel("dia","brincadeira","Brincadeira\n*para o Natal*"),360,640,"r3_capa.png")]
    for h,w,hh,o in jobs: await render(h,w,hh,o)
    for c in ("c1","c2"): await render(story(f"out_{c}/{c}_01.png"),360,640,f"out_{c}/{c}_story.png")
asyncio.run(main())
