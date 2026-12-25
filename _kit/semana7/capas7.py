import sys, asyncio; sys.path.insert(0,'/home/claude/k/produtor')
from capas_lib import *
STAR='<svg width="30" height="30" viewBox="0 0 24 24"><path d="M12 2l2.6 6.9L22 9.3l-5.8 4.6L18.2 21 12 17l-6.2 4 2-7.1L2 9.3l7.4-.4z" fill="#FF7A66"/></svg>'
SB='box-shadow:0 3px 0 rgba(16,43,63,.1)'
CHK=f'<svg width="30" height="30" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="{P}"/><path d="M7 12.5l3.5 3.5L17 9" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ER=lambda s: f'<span style="text-decoration:underline wavy {C} 2px;text-underline-offset:4px">{s}</span>'
CARTA=lambda svg,txt: f'<div style="width:92px;background:#fff;{SB};border-radius:18px;padding:12px 6px;display:flex;flex-direction:column;align-items:center;gap:6px">{svg}<span class="t" style="font-size:15px;color:{N}">{txt}</span></div>'
CROCHE=f'<svg width="60" height="60" viewBox="0 0 48 48" fill="none" stroke-linecap="round"><circle cx="22" cy="24" r="16" fill="{C}"/><path d="M9 18c9-3 19 1 25 9M8 26c8-3 17 1 22 9M14 11c8 0 17 5 22 13" stroke="#fff" stroke-width="2.4"/><path d="M30 38c5 4 9 3 14 2" stroke="{C}" stroke-width="2.6"/></svg>'
VIOLAO=f'<svg width="60" height="60" viewBox="0 0 48 48"><path d="M29 17L41 5" stroke="{N}" stroke-width="4" stroke-linecap="round"/><path d="M38 4l6 6" stroke="{N}" stroke-width="5" stroke-linecap="round"/><circle cx="17" cy="31" r="12" fill="{P}"/><circle cx="26" cy="22" r="8" fill="{P}"/><circle cx="21" cy="27" r="4" fill="#FFF7EF"/></svg>'
VASO=f'<svg width="60" height="60" viewBox="0 0 48 48"><path d="M24 30V14" stroke="{P}" stroke-width="3" stroke-linecap="round"/><path d="M24 20c-9 0-12-5-12-11 8 0 12 4 12 11zM24 16c0-7 4-11 12-11 0 7-4 11-12 11z" fill="{P}"/><path d="M12 29h24l-3 15H15z" fill="{C}"/></svg>'
CENAS.update({
"corrigir": f'''<div style="display:flex;flex-direction:column;gap:12px;width:290px">
 <div class="b" style="align-self:flex-end;background:#D9F2EE;{SB};color:{N};font-size:20px;font-weight:700;line-height:1.45;padding:10px 15px;border-radius:18px 18px 5px 18px">Oi {ER("lucia")}, {ER("agente")} vai<br>ai no domingo</div>
 <svg style="align-self:center" width="34" height="34" viewBox="0 0 48 48" fill="none" stroke="{C}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><path d="M24 6v32M12 27l12 12 12-12"/></svg>
 <div class="b" style="align-self:flex-start;background:#fff;{SB};color:{N};font-size:20px;font-weight:700;line-height:1.35;padding:10px 15px;border-radius:18px 18px 18px 5px;display:flex;gap:10px;align-items:center">{CHK}<span>Oi, Lúcia! A gente<br>vai aí no domingo.</span></div></div>''',
"algoritmo": f'''<div style="position:relative;width:262px;background:#fff;border-radius:18px;padding:16px 18px 18px;transform:rotate(-2deg)">
 <div class="t" style="font-size:22px;color:{P};margin-bottom:8px">Receita</div>
 {''.join(f'<div style="display:flex;gap:10px;align-items:center;margin-top:8px"><span class="t" style="width:28px;height:28px;border-radius:8px;background:{C};color:#fff;font-size:16px;display:flex;align-items:center;justify-content:center">{n}</span><span class="b" style="font-size:18px;font-weight:700;color:{N}">{s}</span></div>' for n,s in ((1,"Vê o que você curte"),(2,"Junta tudo"),(3,"Mostra mais")))}</div>''',
"ipva": f'''<div style="position:relative;width:190px;height:240px;background:{N};border-radius:26px;border:6px solid #FFF7EF;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px">
 <svg width="86" height="46" viewBox="0 0 86 46"><path d="M6 30c0-7 4-9 12-10l9-12c2-3 4-4 8-4h18c4 0 7 1 9 4l8 11c8 1 11 4 11 11v4H6z" fill="#FFF7EF"/><path d="M27 19l6-9h9v9zM46 10h9c2 0 3 1 4 2l5 7H46z" fill="{P}"/><circle cx="23" cy="35" r="8" fill="{C}"/><circle cx="63" cy="35" r="8" fill="{C}"/></svg>
 <div class="b" style="background:#FFF7EF;color:{N};font-size:16px;font-weight:700;line-height:1.3;padding:8px 11px;border-radius:14px 14px 14px 4px">IPVA com desconto!<br><span style="color:{P};text-decoration:underline">Pague aqui</span></div>
 <div class="t" style="position:absolute;top:186px;left:-34px;font-size:34px;color:{C};border:5px solid {C};border-radius:10px;padding:0 10px;transform:rotate(-14deg);background:rgba(11,94,107,.95)">GOLPE</div></div>''',
"tempo": f'''<div style="position:relative;width:210px;height:210px;display:flex;align-items:center;justify-content:center">
 <div style="width:170px;background:#fff;border-radius:20px;overflow:hidden;text-align:center"><div class="t" style="background:{C};color:#fff;font-size:22px;padding:8px 0">JANEIRO</div><div class="t" style="font-size:96px;line-height:1.15;color:{P}">1</div></div>
 <div class="b" style="position:absolute;bottom:-4px;right:-44px;background:#D9F2EE;color:{N};font-size:17px;font-weight:700;padding:8px 12px;border-radius:14px 14px 4px 14px">Minha 1ª pergunta</div></div>''',
"passatempo": f'''<div style="display:flex;flex-direction:column;align-items:center;gap:14px"><div style="display:flex;gap:10px">{CARTA(CROCHE,"crochê")}{CARTA(VIOLAO,"violão")}{CARTA(VASO,"jardim")}</div>
 <div class="b" style="background:#fff;color:{N};font-size:18px;font-weight:700;padding:9px 13px;border-radius:18px 18px 18px 5px;{SB};display:flex;gap:8px;align-items:center">{STAR}Plano para uma semana</div></div>''',
})
def story(capa_png):
    im="data:image/png;base64,"+base64.b64encode(open(capa_png,'rb').read()).decode()
    return f'''<div id="cv" style="width:360px;height:640px;position:relative;overflow:hidden;background:{P}">
 <div class="t" style="position:absolute;top:70px;left:0;right:0;text-align:center;font-size:36px;line-height:1.05;color:#fff">Post novo<br><span style="color:{C}">no perfil</span></div>
 <img src="{im}" style="position:absolute;top:162px;left:36px;width:288px;height:360px;border-radius:14px;box-shadow:0 8px 24px rgba(0,0,0,.25)">
 <div class="t" style="position:absolute;top:545px;left:0;right:0;text-align:center;font-size:19px;color:#fff">Toque no nosso nome e veja.</div></div>'''
async def main():
    jobs=[(capa_carrossel("trad","algoritmo","Algoritmo?\n*É uma receita.*"),420,525,"out_c1/c1_01.png"),
          (capa_carrossel("medo","tempo","Nunca usei IA.\n*Ainda dá tempo?*"),420,525,"out_c2/c2_01.png"),
          (capa_reel("passo","corrigir","Medo de\n*escrever errado?*"),360,640,"r1_capa.png"),
          (capa_reel("seg","ipva","IPVA por\n*mensagem?*"),360,640,"r2_capa.png"),
          (capa_reel("dia","passatempo","Quer aprender\n*algo novo?*"),360,640,"r3_capa.png")]
    for h,w,hh,o in jobs: await render(h,w,hh,o)
    for c in ("c1","c2"): await render(story(f"out_{c}/{c}_01.png"),360,640,f"out_{c}/{c}_story.png")
if __name__=="__main__": asyncio.run(main())
