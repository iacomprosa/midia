"""Reel 3 — Médico falso (segurança). Padrão de gancho 4.1 do manual. setTime(t)."""
import base64, json
from pathlib import Path

ROOT = Path("/home/claude/iacomprosa")
F = ROOT / "fonts"
def b64(p): return base64.b64encode(Path(p).read_bytes()).decode()

faces = "".join(
    [f"@font-face{{font-family:'Nunito';font-weight:{w};src:url(data:font/woff2;base64,{b64(F/'fontsource-nunito-5.3.0/package/files'/f'nunito-latin-{w}-normal.woff2')}) format('woff2');}}" for w in (800, 900)]
    + [f"@font-face{{font-family:'Nunito Sans';font-weight:{w};src:url(data:font/woff2;base64,{b64(F/'fontsource-nunito-sans-5.3.0/package/files'/f'nunito-sans-latin-{w}-normal.woff2')}) format('woff2');}}" for w in (400, 600, 700)]
)
SYM_DARK = "data:image/svg+xml;base64," + b64(ROOT / "marca/logo_tile.svg")
SYM_LIGHT = "data:image/svg+xml;base64," + b64(ROOT / "marca/simbolo_transparente.svg")

# Tempos do alinhamento da narração (s)
T = dict(stamp=0.9, s2=2.55, s3=7.85, s4=12.83, diab=16.68, s5=19.69, sohoje=21.69, s6=24.32,
         s7=30.79, perg=32.67, conhece=34.67, mande=36.89, fim=39.1, total=44.0)

DOC = """<svg width="{w}" height="{h}" viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="#FFF7EF"/>
<g transform="translate(26 22) scale(1)" fill="none" stroke="#0B5E6B" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round">
<path d="M8 4v18a12 12 0 0024 0V4"/><path d="M20 34v8a12 12 0 0024 0v-6"/><circle cx="44" cy="30" r="5.5"/></g>
<path d="M18 22h10M23 17v10" stroke="#FF7A66" stroke-width="4" stroke-linecap="round"/></svg>"""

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
.cena{position:absolute;left:24px;right:24px;top:205px;height:315px;opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px}
.lbl{position:absolute;top:558px;left:0;right:0;text-align:center;font-size:8.5px;line-height:1.3;opacity:.6;font-weight:600}
.card{width:100%;background:#fff;border-radius:20px;padding:16px;box-shadow:0 2px 0 rgba(16,43,63,.08);display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center}
.big{font-size:20px;line-height:1.2}
.chip{font-size:14px;font-weight:800;padding:6px 12px;border-radius:14px;background:#FFE3DD;color:#B4452F;opacity:0}
.num{width:38px;height:38px;border-radius:50%;background:#FF7A66;color:#fff;display:flex;align-items:center;justify-content:center;font-size:20px;flex:none}
/* gancho: vídeo anúncio */
#ad{position:relative;width:212px;height:356px;border-radius:30px;background:#102B3F;overflow:hidden;border:8px solid #102B3F;box-shadow:inset 0 0 0 1px #2c4a63}
#ad .tela{position:absolute;inset:0;border-radius:22px;background:linear-gradient(#1d3b52,#0f2a3d)}
#ad .notch{position:absolute;top:6px;left:50%;width:60px;height:14px;margin-left:-30px;border-radius:8px;background:#102B3F}
#ad .nome{position:absolute;top:186px;left:0;right:0;text-align:center;color:#fff;font-size:15px}
#ad .ondas{position:absolute;top:212px;left:50%;transform:translateX(-50%);display:flex;gap:4px;align-items:center;height:26px}
#ad .ondas i{display:block;width:5px;border-radius:3px;background:#FF7A66}
#ad .pat{position:absolute;top:26px;left:14px;font-size:10px;color:#fff;opacity:.8;font-weight:700}
#ad .doc{position:absolute;left:50%;top:54px;transform:translateX(-50%)}
#ad .ban{position:absolute;left:8px;right:8px;bottom:34px;background:#FFF7EF;color:#102B3F;border-radius:10px;padding:8px 4px;font-size:14px;line-height:1.15;text-align:center}
#ad .bar{position:absolute;left:12px;right:12px;bottom:16px;height:4px;border-radius:2px;background:rgba(255,255,255,.25)}
#ad .bar i{display:block;height:100%;border-radius:2px;background:#fff}
#stamp{position:absolute;left:50%;top:120px;margin-left:-95px;width:190px;text-align:center;border:5px solid #FF7A66;color:#FF7A66;background:rgba(255,247,239,.92);border-radius:12px;font-size:44px;letter-spacing:3px;padding:2px 0;opacity:0}
/* cópia */
.par{display:flex;gap:14px;align-items:center}
.mini{width:118px;height:150px;border-radius:16px;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding-bottom:10px;gap:6px;position:relative;overflow:hidden}
.mini .tg{font-size:11.5px;font-weight:800}
#scan{position:absolute;left:0;right:0;height:3px;background:#FF7A66;opacity:.7}
/* site */
.url{width:100%;display:flex;align-items:center;gap:8px;background:#F2EEE9;border-radius:12px;padding:10px 12px;font-size:13.5px;font-weight:700;text-align:left}
#share{position:absolute;left:24px;right:24px;top:235px;opacity:0;display:flex;flex-direction:column;align-items:center;gap:14px;text-align:center}
#endcard{position:absolute;inset:0;background:#0B5E6B;opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;text-align:center;padding:30px}
</style></head><body><div id="stage">
<svg class="blob deco" style="top:0;right:0" width="66" height="64" viewBox="0 0 132 128"><path d="M34 0h98v104c-18 8-36-4-44-26C82 56 60 50 44 30 38 22 34 10 34 0z" fill="#FF7A66"/><path d="M62 0h70v62c-13 3-27-5-34-19C92 30 72 26 64 14 62 10 62 4 62 0z" fill="#0B5E6B"/></svg>
<svg class="blob deco" style="bottom:0;left:0" width="170" height="56" viewBox="0 0 170 56"><path d="M0 12c26-5 50 5 70 22 20 18 48 24 100 20v2H0z" fill="#0B5E6B"/></svg>
<div id="top"><img src="__SYM_DARK__" style="width:54px;height:54px;border-radius:12px"><div style="text-align:center"><div class="t" style="font-size:25px;line-height:.95;letter-spacing:-.4px"><span style="color:#0B5E6B">IA</span> com <span style="color:#FF7A66">Prosa</span></div><div style="font-size:12.5px;font-weight:600;line-height:1.1;margin-top:1px">IA em conversa simples.</div></div></div>
<div id="cap" class="t"></div>

<div class="cena" id="c1" style="top:178px;height:372px">
  <div id="ad"><div class="tela"></div><div class="notch"></div>
    <div class="pat">Patrocinado</div>
    <div class="doc">__DOC_BIG__</div>
    <div class="nome t">"Médico famoso"</div>
    <div class="ondas"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
    <div class="ban t">Remédio cura diabetes<br>em 7 dias!</div>
    <div class="bar"><i id="prog"></i></div>
    <div id="stamp" class="t">FALSO</div>
  </div>
</div>
<div class="lbl" id="lbl1">Tela ilustrativa.</div>

<div class="cena" id="c2">
  <div class="par">
    <div class="mini" style="border:3px solid #0B5E6B">__DOC_S__<div class="tg" style="color:#0B5E6B">Médico de verdade</div></div>
    <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#102B3F" stroke-width="3" stroke-linecap="round"><path d="M4 12h15M13 6l6 6-6 6"/></svg>
    <div class="mini" style="border:3px dashed #FF7A66">__DOC_S__<div class="tg" style="color:#FF7A66">Cópia feita<br>por programa</div><div id="scan"></div></div>
  </div>
  <div class="card" style="padding:12px"><div style="font-size:15px;font-weight:700">Rosto e voz copiados para vender remédio milagroso.</div></div>
</div>

<div class="cena" id="c3">
  <svg width="110" height="110" viewBox="0 0 48 48" fill="none" stroke="#0B5E6B" stroke-width="3" stroke-linejoin="round"><path d="M24 5l15 6v11c0 10-6.5 17-15 21-8.5-4-15-11-15-21V11z"/><path d="M24 16v10" stroke="#FF7A66" stroke-linecap="round"/><circle cx="24" cy="32" r="1.8" fill="#FF7A66" stroke="none"/></svg>
  <div class="t" style="font-size:26px;line-height:1.1">3 sinais<br><span style="color:#FF7A66">em 30 segundos</span></div>
</div>

<div class="cena" id="c4">
  <div class="card"><div class="num t">1</div><div class="t big">Promete curar doença<br>séria, e rápido</div>
    <div style="display:flex;gap:8px;flex-wrap:wrap;justify-content:center"><span class="chip" id="ch1">Diabetes</span><span class="chip" id="ch2">Pressão</span><span class="chip" id="ch3">Dor nas juntas</span></div></div>
</div>

<div class="cena" id="c5">
  <div class="card"><div class="num t">2</div><div class="t big">Pressa</div>
    <div class="t" id="relogio" style="font-size:34px;color:#FF7A66;letter-spacing:1px">00:09:59</div>
    <div class="chip" id="ch4" style="font-size:16px">Só hoje! Últimas unidades</div></div>
</div>

<div class="cena" id="c6">
  <div class="card"><div class="num t">3</div><div class="t big">O link leva para<br>um site estranho</div>
    <div class="url" style="border:2px solid #FF7A66"><svg width="18" height="18" viewBox="0 0 24 24" fill="#FF7A66"><path d="M12 2L1 21h22zM11 9h2v6h-2zm0 8h2v2h-2z"/></svg><span>www.oferta-milagre-hoje…</span></div>
    <div style="font-size:13px;font-weight:700;opacity:.75">e não para uma farmácia conhecida</div></div>
</div>

<div class="cena" id="c7">
  <div class="card" style="flex-direction:row;justify-content:center;gap:14px"><svg width="54" height="54" viewBox="0 0 48 48" fill="none" stroke="#102B3F" stroke-width="3" stroke-linejoin="round"><path d="M6 8h6l5 22h20l4-14H14"/><circle cx="20" cy="38" r="3"/><circle cx="34" cy="38" r="3"/><path d="M8 4l34 40" stroke="#FF7A66" stroke-width="4" stroke-linecap="round"/></svg><div class="t" style="font-size:26px">Não compre.</div></div>
  <div class="card" id="medico" style="opacity:0"><svg width="48" height="48" viewBox="0 0 48 48" fill="none" stroke="#0B5E6B" stroke-width="3" stroke-linecap="round"><path d="M12 6v12a8 8 0 0016 0V6"/><path d="M20 26v6a8 8 0 0016 0v-4"/><circle cx="36" cy="24" r="4"/></svg><div class="t big">Pergunte ao seu<br>médico de verdade</div></div>
</div>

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
function pad(n){ return String(n).padStart(2,'0'); }
function setTime(t){
  if(t<T.s2) caption('<span class="hk">Ele nunca<br><span class="c">disse isso.</span></span>');
  else if(t<T.s3) caption('Rosto e voz <span class="c">copiados</span>');
  else if(t<T.s4) caption('Sinais de <span class="c">golpe</span>');
  else if(t<T.s5) caption('Promete <span class="c">cura rápida</span>');
  else if(t<T.s6) caption('Muita <span class="c">pressa</span>');
  else if(t<T.s7) caption('Site <span class="c">estranho</span>');
  else caption('Viu isso? <span class="c">Não compre.</span>');
  // gancho: quadro 0 já cheio, sem marca
  const h = t<T.s2 ? Math.min(1,(T.s2-t)/0.35) : 0;
  $('c1').style.opacity = h; $('lbl1').style.opacity = 0.6*h;
  $('cap').style.top = t<T.s2 ? '66px' : '142px';
  $('top').style.opacity = t<T.s2-0.3 ? 0 : Math.min(1,(t-(T.s2-0.3))/0.4);
  $('prog').style.width = Math.min(100, 20 + t*25) + '%';
  document.querySelectorAll('#ad .ondas i').forEach((b,k)=>{ b.style.height = (6 + 18*Math.abs(Math.sin(t*9 + k*1.3))).toFixed(1)+'px'; });
  const sp = t<T.stamp?0:Math.min(1,(t-T.stamp)/0.18);
  $('stamp').style.opacity = sp; $('stamp').style.transform = `rotate(-14deg) scale(${(1.6-0.6*sp).toFixed(3)})`;
  $('c2').style.opacity = fade(t, T.s2, T.s3);
  $('scan').style.top = (10 + ((t*90)%130)).toFixed(0)+'px';
  $('c3').style.opacity = fade(t, T.s3, T.s4);
  $('c4').style.opacity = fade(t, T.s4, T.s5);
  $('ch1').style.opacity = inn(t,T.diab); $('ch2').style.opacity = inn(t,T.diab+0.6); $('ch3').style.opacity = inn(t,T.diab+1.2);
  $('c5').style.opacity = fade(t, T.s5, T.s6);
  const r = Math.max(0, 599 - Math.floor(Math.max(0,t-T.s5)*1)); $('relogio').textContent = '00:'+pad(Math.floor(r/60))+':'+pad(r%60);
  $('ch4').style.opacity = inn(t,T.sohoje);
  $('c6').style.opacity = fade(t, T.s6, T.s7);
  $('c7').style.opacity = fade(t, T.s7, T.conhece); $('medico').style.opacity = inn(t,T.perg);
  if(t>=T.conhece) caption('Avise <span class="c">a família</span>');
  $('share').style.opacity = fade(t, T.conhece, T.fim+0.3);
  $('cap').style.opacity = t>=T.fim-0.3 ? 0 : 1;
  $('endcard').style.opacity = t < T.fim-0.3 ? 0 : Math.min(1,(t-(T.fim-0.3))/0.6);
}
window.setTime=setTime; setTime(0);
</script></body></html>"""

html = (HTML.replace("__FACES__", faces).replace("__SYM_DARK__", SYM_DARK).replace("__SYM_LIGHT__", SYM_LIGHT)
        .replace("__DOC_BIG__", DOC.format(w=120, h=120)).replace("__DOC_S__", DOC.format(w=74, h=74))
        .replace("__T__", json.dumps(T)))
out = ROOT / "reel" / "reel3.html"
out.write_text(html, encoding="utf-8")
print(out)
