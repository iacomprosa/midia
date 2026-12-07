import sys, asyncio; sys.path.insert(0,'/home/claude/k/produtor')
from capas_lib import *
STAR='<svg width="30" height="30" viewBox="0 0 24 24"><path d="M12 2l2.6 6.9L22 9.3l-5.8 4.6L18.2 21 12 17l-6.2 4 2-7.1L2 9.3l7.4-.4z" fill="#FF7A66"/></svg>'
CENAS.update({
"gratis": f'''<div style="display:flex;flex-direction:column;align-items:center;gap:14px"><div style="width:250px;background:#fff;border-radius:22px;padding:16px 18px;display:flex;flex-direction:column;gap:10px">
 <div class="b" style="align-self:flex-end;background:#D9F2EE;color:{N};font-size:19px;font-weight:700;padding:9px 13px;border-radius:18px 18px 5px 18px">Me dá uma receita?</div>
 <div class="b" style="align-self:flex-start;background:#F4F0EB;color:{N};font-size:19px;font-weight:700;padding:9px 13px;border-radius:18px 18px 18px 5px">Claro! Anote aí...</div></div>
 <div class="t" style="font-size:30px;color:{CR};background:{C};border-radius:16px;padding:4px 18px;transform:rotate(-4deg)">R$ 0,00</div></div>''',
"inventa": f'''<div style="width:290px;display:flex;flex-direction:column;gap:12px">
 <div class="b" style="align-self:flex-end;background:#FFF7EF;color:{N};font-size:20px;font-weight:700;padding:11px 15px;border-radius:20px 20px 6px 20px">Amanhã é feriado?</div>
 <div style="align-self:flex-start;position:relative"><div class="b" style="background:#fff;color:{N};font-size:20px;font-weight:700;padding:11px 15px;border-radius:20px 20px 20px 6px">Sim! Feriado<br>nacional, com<br>certeza.</div>
 <div class="t" style="position:absolute;right:-46px;top:-14px;width:54px;height:54px;border-radius:50%;background:{N};color:{C};font-size:40px;display:flex;align-items:center;justify-content:center">?</div></div>
 <div class="b" style="font-size:10.5px;font-weight:600;color:#FFF7EF;opacity:.75">Conversa ilustrativa, não é print real.</div></div>''',
"desenho": f'''<div style="position:relative;width:220px;height:220px;background:#fff;border:10px solid {P};border-radius:18px;display:flex;align-items:center;justify-content:center">
 <svg width="150" height="170" viewBox="0 0 100 115"><path d="M50 8L80 50H66L88 80H12L34 50H20z" fill="{P}"/><rect x="44" y="80" width="12" height="14" fill="{N}"/><circle cx="40" cy="45" r="4" fill="{C}"/><circle cx="60" cy="62" r="4" fill="{C}"/><circle cx="35" cy="70" r="4" fill="#F2C14E"/><rect x="18" y="94" width="20" height="16" rx="2" fill="{C}"/><rect x="62" y="96" width="18" height="14" rx="2" fill="#F2C14E"/></svg>
 <div style="position:absolute;top:-22px;right:-22px">{STAR.replace('30','46')}</div></div>''',
"famoso": f'''<div style="position:relative;width:180px;height:240px;background:{N};border-radius:26px;border:6px solid #FFF7EF;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;overflow:visible">
 <svg width="90" height="90" viewBox="0 0 48 48"><circle cx="24" cy="17" r="9" fill="#5E7A8C"/><path d="M8 44c2-10 8-15 16-15s14 5 16 15z" fill="#5E7A8C"/></svg>
 <div class="t" style="font-size:16px;color:#fff;background:{C};border-radius:12px;padding:6px 14px">Doe agora</div>
 <div class="t" style="position:absolute;top:84px;left:-34px;font-size:40px;color:{C};border:5px solid {C};border-radius:10px;padding:0 10px;transform:rotate(-14deg);background:rgba(11,94,107,.85)">FALSO</div></div>''',
"natal": f'''<div style="width:270px;background:#fff;border-radius:22px;padding:18px 20px;box-shadow:0 3px 0 rgba(16,43,63,.08)">
 <div class="t" style="font-size:19px;color:{P};margin-bottom:8px;display:flex;align-items:center;gap:8px">{STAR} Rascunho da IA</div>
 <div class="b" style="font-size:20px;font-weight:700;line-height:1.45;color:{N}">Família querida,<br>que saudade de<br>reunir <span style="color:{C};text-decoration:underline">todo mundo</span>!<br>Feliz Natal!</div></div>''',
})
def story(capa_png, out):
    import base64
    im="data:image/png;base64,"+base64.b64encode(open(capa_png,'rb').read()).decode()
    return f'''<div id="cv" style="width:360px;height:640px;position:relative;overflow:hidden;background:{P}">
 <div class="t" style="position:absolute;top:70px;left:0;right:0;text-align:center;font-size:36px;line-height:1.05;color:#fff">Post novo<br><span style="color:{C}">no perfil</span></div>
 <img src="{im}" style="position:absolute;top:162px;left:36px;width:288px;height:360px;border-radius:14px;box-shadow:0 8px 24px rgba(0,0,0,.25)">
 <div class="t" style="position:absolute;top:545px;left:0;right:0;text-align:center;font-size:19px;color:#fff">Toque no nosso nome e veja.</div></div>'''
async def main():
    jobs=[(capa_carrossel("medo","gratis","Usar a IA\n*custa dinheiro?*"),420,525,"out_c1/c1_01.png"),
          (capa_carrossel("trad","inventa","Alucinação?\n*É invenção.*"),420,525,"out_c2/c2_01.png"),
          (capa_reel("passo","desenho","A IA também\n*desenha.*"),360,640,"r1_capa.png"),
          (capa_reel("seg","famoso","Vídeo de famoso?\n*Desconfie.*"),360,640,"r2_capa.png"),
          (capa_reel("dia","natal","Mensagem de Natal\n*com a sua cara*"),360,640,"r3_capa.png")]
    for h,w,hh,o in jobs: await render(h,w,hh,o)
    for c in ("c1","c2"): await render(story(f"out_{c}/{c}_01.png",None),360,640,f"out_{c}/{c}_story.png")
asyncio.run(main())
