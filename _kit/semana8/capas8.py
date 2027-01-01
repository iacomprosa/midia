import sys, asyncio; sys.path.insert(0,'/home/claude/k/produtor'); sys.path.insert(0,'/home/claude/midia/_kit/semana7')
from capas_lib import *
from capas7 import SB, STAR, story
def PLANTA(w,bg="#DCEBF2"): return f'''<svg width="{w}" height="{int(w*1.1)}" viewBox="0 0 100 110"><rect width="100" height="110" rx="9" fill="{bg}"/><path d="M0 92h100v9a9 9 0 0 1-9 9H9a9 9 0 0 1-9-9z" fill="#F2D9C8"/>
<path d="M50 74V34M50 66C40 62 32 56 27 46M50 62c10-3 18-9 23-19" stroke="{P}" stroke-width="3" fill="none" stroke-linecap="round"/>
<g fill="{P}"><path d="M50 42c-13-6-16-19-10-31 12 5 17 18 10 31z"/><path d="M50 44c1-13 9-21 23-22 1 13-9 22-23 22z"/><path d="M28 48C15 50 7 43 5 31c13-2 23 5 23 17z"/><path d="M72 45c2-10 10-16 22-15 0 11-9 18-22 15z"/><path d="M40 62c-9 5-18 3-25-5 8-7 19-5 25 5z"/><path d="M60 62c9 6 19 4 26-4-8-7-20-6-26 4z"/></g>
<g stroke="#DCEBF2" stroke-width="1.6" stroke-linecap="round"><path d="M42 17l6 18M67 27L54 40M10 36l13 9M88 34l-12 9M21 58h14M80 59H66"/></g>
<path d="M33 72h34l-5 26H38z" fill="{C}"/><rect x="30" y="68" width="40" height="8" rx="3" fill="#E8604B"/></svg>'''
DINO=f'<svg width="92" height="76" viewBox="0 0 92 76"><path d="M6 60c10 2 16-4 20-14 5-12 16-16 28-13 4-2 5-8 5-14 0-9 7-14 16-14 8 0 13 5 13 11 0 5-4 7-9 7h-5c-1 8 0 14-3 22-2 6-6 10-11 12v11h-9V58H40v10h-9V57c-8 7-19 9-25 3z" fill="{P}"/><path d="M28 41l2-9 8 5 3-9 8 5 4-7 5 7" fill="{C}"/><circle cx="76" cy="14" r="2.6" fill="#fff"/></svg>'
LUA='<svg width="34" height="34" viewBox="0 0 24 24"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4 8.5 8.5 0 1 0 20 14.5z" fill="#F2C14E"/></svg>'
EST=lambda s: f'<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 2l2.6 6.9L22 9.3l-5.8 4.6L18.2 21 12 17l-6.2 4 2-7.1L2 9.3l7.4-.4z" fill="#F2C14E"/></svg>'
LIVRO=f'''<div style="position:relative;width:282px;height:196px">
 <div style="position:absolute;inset:8px 0 0 0;background:{C};border-radius:14px"></div>
 <div style="position:absolute;left:9px;top:0;width:131px;height:186px;background:#fff;border-radius:12px 3px 3px 12px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;border:2px solid #F2D9C8"><div style="display:flex;gap:12px;align-items:center">{LUA}{EST(16)}{EST(22)}</div>{DINO}</div>
 <div style="position:absolute;right:9px;top:0;width:131px;height:186px;background:#fff;border-radius:3px 12px 12px 3px;display:flex;flex-direction:column;justify-content:center;gap:9px;padding:0 14px;border:2px solid #F2D9C8"><div class="t" style="font-size:19px;line-height:1.1;color:{P}">Era uma vez...</div>{''.join(f'<div style="height:6px;border-radius:3px;background:#E6D8CC;width:{w}%"></div>' for w in (100,90,100,75,95,55))}</div></div>'''
CENAS.update({
"foto": f'''<div style="position:relative;display:flex;align-items:center;justify-content:center"><div style="background:#fff;{SB};border-radius:16px;padding:10px 10px 12px;transform:rotate(-4deg)">{PLANTA(172)}</div>
 <div class="t" style="position:absolute;right:-46px;top:6px;width:76px;height:76px;border-radius:50% 50% 50% 10px;background:{C};color:#fff;font-size:50px;display:flex;align-items:center;justify-content:center">?</div></div>''',
"gerativa": f'''<div style="display:flex;align-items:center;gap:14px"><div class="b" style="background:{N};color:#FFF7EF;font-size:19px;font-weight:700;line-height:1.3;padding:13px 15px;border-radius:18px 18px 5px 18px">Crie um<br>desenho de<br>uma planta</div>
 <svg width="34" height="34" viewBox="0 0 48 48" fill="none" stroke="#FFF7EF" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><path d="M10 24h30M28 12l12 12-12 12"/></svg>
 <div style="background:#fff;border-radius:16px;padding:9px;transform:rotate(3deg)">{PLANTA(138)}</div></div>''',
"vida": f'''<div style="position:relative;width:200px;height:240px;background:{N};border-radius:26px;border:6px solid #FFF7EF;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;padding-bottom:36px">
 <svg width="56" height="56" viewBox="0 0 48 48"><path d="M24 5l20 36H4z" fill="{C}" stroke="{C}" stroke-width="4" stroke-linejoin="round"/><path d="M24 17v12" stroke="#fff" stroke-width="4.5" stroke-linecap="round"/><circle cx="24" cy="35.5" r="2.7" fill="#fff"/></svg>
 <div class="b" style="background:#FFF7EF;color:{N};font-size:16px;font-weight:700;line-height:1.3;padding:8px 11px;border-radius:14px 14px 14px 4px">Benefício bloqueado!<br><span style="color:{P};text-decoration:underline">Faça a prova de vida</span></div>
 <div class="t" style="position:absolute;top:180px;left:-34px;font-size:34px;color:{C};border:5px solid {C};border-radius:10px;padding:0 10px;transform:rotate(-14deg);background:rgba(11,94,107,.95)">GOLPE</div></div>''',
"le": f'''<div style="position:relative;width:290px;height:220px"><div style="position:absolute;left:10px;top:8px;width:230px;display:flex;flex-direction:column;gap:10px">
 <div class="b" style="align-self:flex-start;background:#fff;color:{N};font-size:18px;font-weight:700;padding:10px 14px;border-radius:16px 16px 16px 4px">Mãe, chegou bem?</div>
 <div class="b" style="align-self:flex-end;background:#D9F2EE;color:{N};font-size:18px;font-weight:700;padding:10px 14px;border-radius:16px 16px 4px 16px">Cheguei, filha!</div>
 <div class="b" style="align-self:flex-start;background:#fff;color:{N};font-size:18px;font-weight:700;padding:10px 14px;border-radius:16px 16px 16px 4px">Domingo tem bolo</div></div>
 <svg style="position:absolute;right:0;bottom:-6px" width="104" height="118" viewBox="0 0 48 54"><path d="M13 24v-8a11 11 0 0 1 22 0v8" fill="none" stroke="#FFF7EF" stroke-width="5"/><rect x="5" y="23" width="38" height="28" rx="7" fill="{C}"/><circle cx="24" cy="35" r="4" fill="#fff"/><path d="M24 36v7" stroke="#fff" stroke-width="3.6" stroke-linecap="round"/></svg></div>''',
"historia": LIVRO,
})
async def main():
    jobs=[(capa_carrossel("trad","gerativa","IA generativa?\n*É a que cria.*"),420,525,"out_c1/c1_01.png"),
          (capa_carrossel("medo","le","A IA lê minhas\n*conversas?*"),420,525,"out_c2/c2_01.png"),
          (capa_reel("passo","foto","Que planta\n*é essa?*"),360,640,"r1_capa.png"),
          (capa_reel("seg","vida","Prova de vida\n*por link?*"),360,640,"r2_capa.png"),
          (capa_reel("dia","historia","História para\n*o neto dormir?*"),360,640,"r3_capa.png")]
    for h,w,hh,o in jobs: await render(h,w,hh,o)
    for c in ("c1","c2"): await render(story(f"out_{c}/{c}_01.png"),360,640,f"out_{c}/{c}_story.png")
if __name__=="__main__": asyncio.run(main())
