"""Semana 2 · Reel 2 — Loja falsa na Black Friday (segurança). Gancho 4.1. setTime(t). Uso: s2_reel2.py tempos.json saida.html"""
import base64, json, sys
from pathlib import Path
K = Path("/home/claude/k"); F = K / "fonts"
def b64(p): return base64.b64encode(Path(p).read_bytes()).decode()
faces = "".join(
    [f"@font-face{{font-family:'Nunito';font-weight:{w};src:url(data:font/woff2;base64,{b64(F/'fontsource-nunito-5.3.0/package/files'/f'nunito-latin-{w}-normal.woff2')}) format('woff2');}}" for w in (800, 900)]
    + [f"@font-face{{font-family:'Nunito Sans';font-weight:{w};src:url(data:font/woff2;base64,{b64(F/'fontsource-nunito-sans-5.3.0/package/files'/f'nunito-sans-latin-{w}-normal.woff2')}) format('woff2');}}" for w in (400, 600, 700)])
SYM_DARK = "data:image/svg+xml;base64," + b64(K / "marca/logo_tile.svg")
SYM_LIGHT = "data:image/svg+xml;base64," + b64(K / "marca/simbolo_transparente.svg")
T = json.load(open(sys.argv[1]))
TV = '<svg width="{s}" height="{s}" viewBox="0 0 48 48" fill="none" stroke="{c}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"><rect x="4" y="9" width="40" height="26" rx="3"/><path d="M17 42h14M24 35v7"/></svg>'

HTML = r"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><style>
__FACES__
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:360px;height:640px;overflow:hidden;background:#FFF7EF;font-family:'Nunito Sans',sans-serif;color:#102B3F}
.t{font-family:'Nunito',sans-serif;font-weight:900}
#stage{position:absolute;inset:0}
.blob{position:absolute}
#top{position:absolute;top:64px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:9px}
#cap{position:absolute;top:142px;left:24px;right:24px;text-align:center;font-size:28px;line-height:1.08;letter-spacing:-.5px}
#cap .c{color:#FF7A66}
.hk{display:block;font-size:42px;line-height:1.05;letter-spacing:-.8px}
.cena{position:absolute;left:24px;right:24px;top:205px;height:315px;opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px}
.lbl{position:absolute;top:530px;left:0;right:0;text-align:center;font-size:8.5px;line-height:1.3;opacity:.6;font-weight:600}
.card{width:100%;background:#fff;border-radius:20px;padding:14px 16px;box-shadow:0 2px 0 rgba(16,43,63,.08);display:flex;flex-direction:column;align-items:center;gap:8px;text-align:center}
.big{font-size:20px;line-height:1.2}
.num{width:38px;height:38px;border-radius:50%;background:#FF7A66;color:#fff;display:flex;align-items:center;justify-content:center;font-size:20px;flex:none}
.risc{position:relative;display:inline-block;opacity:.55}
.risc::after{content:'';position:absolute;left:-4px;right:-4px;top:52%;height:3px;background:#FF7A66;border-radius:2px}
.row{width:100%;display:flex;align-items:center;gap:10px;background:#F2EEE9;border-radius:12px;padding:10px 12px;font-size:15px;font-weight:700;text-align:left}
/* gancho */
#ad{position:relative;width:250px;border-radius:24px;background:#fff;border:3px solid #102B3F;padding:14px 14px 16px;display:flex;flex-direction:column;align-items:center;gap:6px}
#ad .pat{align-self:flex-start;font-size:10px;font-weight:700;opacity:.6}
#ad .preco{font-size:52px;color:#FF7A66;line-height:1;letter-spacing:-1px}
#ad .btn{margin-top:4px;width:100%;background:#0B5E6B;color:#fff;border-radius:12px;padding:9px;font-size:16px}
#stamp{position:absolute;left:50%;top:110px;margin-left:-100px;width:200px;text-align:center;border:5px solid #FF7A66;color:#FF7A66;background:rgba(255,247,239,.94);border-radius:12px;font-size:44px;letter-spacing:3px;padding:2px 0;opacity:0}
#dedo{position:absolute;width:40px;height:40px;border-radius:50%;background:rgba(255,122,102,.35);border:3px solid #FF7A66;left:170px;top:300px}
/* loja montando */
.blk{height:14px;border-radius:7px;background:#E9E2DA;width:100%;opacity:0}
#share{position:absolute;left:24px;right:24px;top:235px;opacity:0;display:flex;flex-direction:column;align-items:center;gap:14px;text-align:center}
#endcard{position:absolute;inset:0;background:#0B5E6B;opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;text-align:center;padding:30px}
</style></head><body><div id="stage">
<svg class="blob deco" style="top:0;right:0" width="66" height="64" viewBox="0 0 132 128"><path d="M34 0h98v104c-18 8-36-4-44-26C82 56 60 50 44 30 38 22 34 10 34 0z" fill="#FF7A66"/><path d="M62 0h70v62c-13 3-27-5-34-19C92 30 72 26 64 14 62 10 62 4 62 0z" fill="#0B5E6B"/></svg>
<svg class="blob deco" style="bottom:0;left:0" width="170" height="56" viewBox="0 0 170 56"><path d="M0 12c26-5 50 5 70 22 20 18 48 24 100 20v2H0z" fill="#0B5E6B"/></svg>
<div id="top"><img src="__SYM_DARK__" style="width:54px;height:54px;border-radius:12px"><div style="text-align:center"><div class="t" style="font-size:25px;line-height:.95;letter-spacing:-.4px"><span style="color:#0B5E6B">IA</span> com <span style="color:#FF7A66">Prosa</span></div><div style="font-size:12.5px;font-weight:600;line-height:1.1;margin-top:1px">IA em conversa simples.</div></div></div>
<div id="cap" class="t"></div>

<div class="cena" id="c1" style="top:200px;height:330px">
  <div id="ad"><div class="pat">Patrocinado · Loja Superofertas</div>
    __TV_BIG__
    <div class="t" style="font-size:17px">TV 55 polegadas</div>
    <div class="t risc" style="font-size:18px">R$ 4.000</div>
    <div class="t preco">R$ 299</div>
    <div class="t btn">Comprar agora</div>
    <div id="stamp" class="t">GOLPE</div>
  </div>
  <div id="dedo"></div>
</div>

<div class="cena" id="c2">
  <div class="card" style="gap:9px">
    <div class="row" style="background:#F2EEE9;font-size:12px;padding:7px 10px"><span style="opacity:.6">loja-superofertas…</span></div>
    <div class="blk" id="b1" style="height:60px"></div>
    <div class="blk" id="b2"></div><div class="blk" id="b3" style="width:70%"></div>
    <div class="row" id="b4" style="opacity:0;justify-content:center;background:#FFE3DD;color:#B4452F"><svg width="22" height="22" viewBox="0 0 24 24" fill="#B4452F"><path d="M8 5v14l11-7z"/></svg>Vídeo com "famoso"</div>
  </div>
  <div class="t" id="b5" style="font-size:22px;opacity:0">Pronta em <span style="color:#FF7A66">poucos minutos</span></div>
</div>

<div class="cena" id="c3">
  <div class="card"><div class="num t">1</div><div class="t big">Preço muito abaixo<br>do normal</div>
    <div style="display:flex;align-items:baseline;gap:14px"><span class="t risc" style="font-size:24px">R$ 4.000</span><span class="t" style="font-size:40px;color:#FF7A66">R$ 299</span></div></div>
</div>

<div class="cena" id="c4">
  <div class="card"><div class="num t">2</div><div class="t big">Só aceita Pix</div>
    <div class="row" style="opacity:.45"><span class="risc" style="opacity:1">Cartão de crédito</span></div>
    <div class="row" style="opacity:.45"><span class="risc" style="opacity:1">Boleto</span></div>
    <div class="row" style="border:2px solid #FF7A66;background:#fff">Pix <span style="margin-left:auto;color:#FF7A66">única opção</span></div></div>
</div>

<div class="cena" id="c5">
  <div class="card"><div class="num t">3</div><div class="t big">Link que chegou por<br>anúncio ou mensagem</div>
    <div style="position:relative;width:100%">
      <div class="row" style="background:#E7F3F1;border-radius:14px 14px 14px 4px;flex-direction:column;align-items:flex-start;gap:3px;font-weight:600">Aproveite! Só hoje 👉<span style="color:#0B5E6B;text-decoration:underline">oferta-tv-hoje.top/p</span></div>
      <svg id="xis" style="position:absolute;left:50%;top:50%;margin:-34px 0 0 -34px;opacity:0" width="68" height="68" viewBox="0 0 24 24" stroke="#FF7A66" stroke-width="3.4" stroke-linecap="round"><path d="M5 5l14 14M19 5L5 19"/></svg>
    </div></div>
</div>

<div class="cena" id="c6">
  <div class="card" style="flex-direction:row;justify-content:flex-start;gap:12px;text-align:left"><div style="width:52px;height:52px;border-radius:13px;background:#0B5E6B;display:flex;align-items:center;justify-content:center;flex:none"><svg width="30" height="30" viewBox="0 0 48 48" fill="none" stroke="#fff" stroke-width="3.5" stroke-linejoin="round"><rect x="8" y="16" width="32" height="24" rx="4"/><path d="M18 16v-4a3 3 0 0 1 3-3h6a3 3 0 0 1 3 3v4"/></svg></div><div class="t big">Abra o aplicativo<br>da loja</div></div>
  <div class="t" id="ou" style="font-size:16px;opacity:0">ou</div>
  <div class="card" id="digite" style="opacity:0"><div class="t big" style="font-size:18px">Digite você mesmo<br>o endereço da loja</div></div>
</div>

<div class="cena" id="c6b">
  <div class="card"><svg width="56" height="56" viewBox="0 0 48 48" fill="none" stroke="#FF7A66" stroke-width="3.5" stroke-linecap="round"><circle cx="24" cy="24" r="18"/><path d="M18 17v14M30 17v14"/></svg><div class="t big">Na dúvida,<br>pare antes de pagar</div></div>
  <div class="card" id="banco" style="opacity:0"><div class="t" style="font-size:17px;line-height:1.25">Já pagou? Avise o seu<br>banco na hora.</div></div>
</div>
<div class="lbl" id="lbl">Telas ilustrativas. Loja e endereço inventados.</div>

<div id="share">
  <svg width="90" height="90" viewBox="0 0 48 48" fill="none" stroke="#0B5E6B" stroke-width="3" stroke-linejoin="round"><path d="M6 22L42 6 30 42l-6-14z"/><path d="M24 28L42 6" stroke="#FF7A66"/></svg>
  <div class="t" style="font-size:24px;line-height:1.15">Mande este vídeo<br><span style="color:#FF7A66">para a família.</span></div>
</div>

<div id="endcard">
  <img src="__SYM_LIGHT__" style="width:180px;height:180px">
  <div class="t" style="font-size:30px;line-height:1.1;color:#fff">Uma coisa por vez.<br><span style="color:#FF7A66">No seu ritmo.</span></div>
  <div class="t" style="font-size:17px;color:#FFF7EF;margin-top:6px"><span>IA</span> com <span style="color:#FF7A66">Prosa</span></div>
  <div style="font-size:12px;color:#FFF7EF;opacity:.85">Siga para aprender um pouco por semana.</div>
</div>
</div>
<script>
const T = __T__;
const $ = id => document.getElementById(id);
const cap = $('cap');
function caption(h){ if(cap.dataset.h!==h){cap.innerHTML=h;cap.dataset.h=h;} }
function fade(t, a, b, d=0.35){ if(t<a||t>=b) return 0; return Math.min(1,(t-a)/d, (b-t)/d); }
function inn(t, a, d=0.4){ return t<a?0:Math.min(1,(t-a)/d); }
function setTime(t){
  const gancho = t < T.laco;
  if(gancho) caption('<span class="hk">TV por R$ 299?<br><span class="c">É golpe.</span></span>');
  else if(t<T.s2) caption('3 sinais de <span class="c">loja falsa</span>');
  else if(t<T.s3) caption('Loja falsa <span class="c">em minutos</span>');
  else if(t<T.s4) caption('1. Preço <span class="c">baixo demais</span>');
  else if(t<T.s5) caption('2. Só aceita <span class="c">Pix</span>');
  else if(t<T.s6) caption('3. Link de <span class="c">anúncio</span>');
  else if(t<T.duvida) caption('Entre pelo <span class="c">app da loja</span>');
  else if(t<T.conhece) caption('Na dúvida, <span class="c">pare</span>');
  else caption('Avise <span class="c">a família</span>');
  const h = t<T.s2 ? Math.min(1,(T.s2-t)/0.35) : 0;
  $('c1').style.opacity = h;
  $('cap').style.top = gancho ? '66px' : '142px';
  $('c1').style.top = gancho ? '200px' : '205px';
  $('top').style.opacity = t<T.laco-0.3 ? 0 : Math.min(1,(t-(T.laco-0.3))/0.4);
  // dedo toca o botão logo no começo
  const d = Math.min(1, t/0.5); $('dedo').style.opacity = t<1.6 ? 1 : Math.max(0,1-(t-1.6)/0.3);
  $('dedo').style.transform = `translate(${(30-30*d).toFixed(1)}px,${(40-40*d).toFixed(1)}px) scale(${t>0.5&&t<0.8?0.85:1})`;
  const sp = t<T.golpe?0:Math.min(1,(t-T.golpe)/0.18);
  $('stamp').style.opacity = sp; $('stamp').style.transform = `rotate(-14deg) scale(${(1.6-0.6*sp).toFixed(3)})`;
  $('c2').style.opacity = fade(t, T.s2, T.s3);
  ['b1','b2','b3'].forEach((id,k)=>$(id).style.opacity = inn(t, T.s2+0.4+k*0.5));
  $('b4').style.opacity = inn(t, T.famoso); $('b5').style.opacity = inn(t, T.s2+2.0);
  $('c3').style.opacity = fade(t, T.s3, T.s4);
  $('c4').style.opacity = fade(t, T.s4, T.s5);
  $('c5').style.opacity = fade(t, T.s5, T.s6);
  const xp = inn(t, T.naotoque, 0.15); $('xis').style.opacity = xp; $('xis').style.transform = `scale(${(1.5-0.5*xp).toFixed(3)})`;
  $('c6').style.opacity = fade(t, T.s6, T.duvida);
  $('ou').style.opacity = inn(t, T.digite-0.3); $('digite').style.opacity = inn(t, T.digite);
  $('c6b').style.opacity = fade(t, T.duvida, T.conhece);
  $('banco').style.opacity = inn(t, T.japagou);
  $('lbl').style.opacity = t < T.conhece ? 0.6 : 0;
  $('share').style.opacity = fade(t, T.conhece, T.fim+0.3);
  $('cap').style.opacity = t>=T.fim-0.3 ? 0 : 1;
  $('endcard').style.opacity = t < T.fim-0.3 ? 0 : Math.min(1,(t-(T.fim-0.3))/0.6);
}
window.setTime=setTime; setTime(0);
</script></body></html>"""
html = (HTML.replace("__FACES__", faces).replace("__SYM_DARK__", SYM_DARK).replace("__SYM_LIGHT__", SYM_LIGHT)
        .replace("__TV_BIG__", TV.format(s=84, c="#102B3F")).replace("__T__", json.dumps(T)))
Path(sys.argv[2]).write_text(html, encoding="utf-8"); print(sys.argv[2])
