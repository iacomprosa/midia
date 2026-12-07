"""Semana 2 · Reel 3 — Lista de compras (dia a dia). Gancho 4.1. setTime(t). Uso: s2_reel2.py tempos.json saida.html"""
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
/* chat */
#chat{position:absolute;left:28px;right:28px;top:205px;height:315px;background:#fff;border-radius:22px;overflow:hidden;opacity:0;display:flex;flex-direction:column}
#chat .hd{display:flex;align-items:center;gap:8px;padding:9px 12px;background:#0B5E6B;color:#fff;font-size:14px;font-weight:700;flex:none}
#chat .hd i{width:24px;height:24px;border-radius:50%;background:conic-gradient(#5b8cff,#b05bff,#5b8cff);display:block}
#msgs{flex:1;padding:10px;display:flex;flex-direction:column;gap:7px;justify-content:flex-end;overflow:hidden}
.me{align-self:flex-end;max-width:86%;background:#D9F2EE;border-radius:14px 14px 4px 14px;padding:7px 10px;font-size:13.5px;font-weight:600;line-height:1.3}
.ia{align-self:flex-start;max-width:92%;background:#F4F0EB;border-radius:14px 14px 14px 4px;padding:7px 10px;font-size:12.5px;line-height:1.35}
.ia b{font-weight:800}
.ia s{text-decoration-color:#FF7A66;text-decoration-thickness:2px;opacity:.5}
#hook{position:absolute;left:30px;right:30px;top:200px;opacity:0}
#hook .ia{max-width:100%;font-size:17.5px;line-height:1.45;box-shadow:0 2px 0 rgba(16,43,63,.08);background:#fff;border-radius:18px;padding:12px 14px}
#share{position:absolute;left:24px;right:24px;top:235px;opacity:0;display:flex;flex-direction:column;align-items:center;gap:14px;text-align:center}
#endcard{position:absolute;inset:0;background:#0B5E6B;opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;text-align:center;padding:30px}
</style></head><body><div id="stage">
<svg class="blob deco" style="top:0;right:0" width="66" height="64" viewBox="0 0 132 128"><path d="M34 0h98v104c-18 8-36-4-44-26C82 56 60 50 44 30 38 22 34 10 34 0z" fill="#FF7A66"/><path d="M62 0h70v62c-13 3-27-5-34-19C92 30 72 26 64 14 62 10 62 4 62 0z" fill="#0B5E6B"/></svg>
<svg class="blob deco" style="bottom:0;left:0" width="170" height="56" viewBox="0 0 170 56"><path d="M0 12c26-5 50 5 70 22 20 18 48 24 100 20v2H0z" fill="#0B5E6B"/></svg>
<div id="top"><img src="__SYM_DARK__" style="width:54px;height:54px;border-radius:12px"><div style="text-align:center"><div class="t" style="font-size:25px;line-height:.95;letter-spacing:-.4px"><span style="color:#0B5E6B">IA</span> com <span style="color:#FF7A66">Prosa</span></div><div style="font-size:12.5px;font-weight:600;line-height:1.1;margin-top:1px">IA em conversa simples.</div></div></div>
<div id="cap" class="t"></div>

<div id="hook"><div class="ia"><b>Almoço de domingo · 6 pessoas</b><br>• 1,5 kg de carne para assar<br>• 1 kg de frango<br>• Arroz, feijão e farofa<br>• Tomate, alface e cebola<br>• Batata para a maionese<br>• Refrigerante e suco<br>• Sobremesa: pudim</div></div>

<div id="chat"><div class="hd"><i></i>Meta AI</div><div id="msgs">
  <div class="me" id="m1" style="display:none"><span id="m1t"></span></div>
  <div class="ia" id="r1" style="display:none"><b>Lista · almoço para 6</b><br>• Carne para assar, frango<br>• Arroz, feijão, farofa, óleo<br>• Tomate, alface, cebola, batata<br>• Refrigerante, suco, pudim</div>
  <div class="me" id="m2" style="display:none"><span id="m2t"></span></div>
  <div class="ia" id="r2" style="display:none"><b>Açougue:</b> carne, frango<br><b>Hortifrúti:</b> tomate, alface, cebola, batata<br><b>Mercearia:</b> <span class="ar">arroz</span>, feijão, farofa, <span class="ol">óleo</span><br><b>Bebidas e doces:</b> refrigerante, suco, pudim</div>
  <div class="me" id="m3" style="display:none"><span id="m3t"></span></div>
</div></div>
<div class="lbl" id="lbl">Conversa ilustrativa, não é print real.</div>

<div class="cena" id="c7">
  <div class="card"><svg width="58" height="58" viewBox="0 0 48 48" fill="none" stroke="#0B5E6B" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><rect x="10" y="6" width="28" height="36" rx="4"/><path d="M17 18l3 3 6-6M17 30l3 3 6-6" stroke="#FF7A66"/></svg>
  <div class="t big">Confira a lista<br>antes de sair</div><div style="font-size:14px;font-weight:700;opacity:.75">Ela também erra.</div></div>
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
const M1='Monte uma lista de compras para um almoço de domingo, para seis pessoas.', M2='Separe por setor do mercado.', M3='Tire o arroz e o óleo, que eu já tenho.';
function caption(h){ if(cap.dataset.h!==h){cap.innerHTML=h;cap.dataset.h=h;} }
function fade(t, a, b, d=0.35){ if(t<a||t>=b) return 0; return Math.min(1,(t-a)/d, (b-t)/d); }
function inn(t, a, d=0.4){ return t<a?0:Math.min(1,(t-a)/d); }
function typed(t, a, b, s){ if(t<a) return ''; const k=Math.min(s.length, Math.round(s.length*(t-a)/(b-a))); return s.slice(0,k); }
function show(id, on){ $(id).style.display = on ? '' : 'none'; }
function setTime(t){
  const gancho = t < T.laco;
  if(gancho) caption('<span class="hk">Essa lista?<br><span class="c">A IA fez.</span></span>');
  else if(t<T.s2) caption('Fique até <span class="c">o fim</span>');
  else if(t<T.s3) caption('Abra a <span class="c">Meta AI</span>');
  else if(t<T.s4) caption('Diga para que <span class="c">é a lista</span>');
  else if(t<T.s5) caption('A lista <span class="c">aparece</span>');
  else if(t<T.s6) caption('Peça: <span class="c">por setor</span>');
  else if(t<T.s7) caption('Tire o que <span class="c">já tem</span>');
  else if(t<T.conhece) caption('Confira <span class="c">antes de sair</span>');
  else caption('Avise <span class="c">a família</span>');
  $('cap').style.top = gancho ? '66px' : '142px';
  $('top').style.opacity = t<T.laco-0.3 ? 0 : Math.min(1,(t-(T.laco-0.3))/0.4);
  $('hook').style.opacity = t<T.s2 ? Math.min(1,(T.s2-t)/0.35) : 0;
  $('hook').style.top = gancho ? '200px' : '205px';
  $('chat').style.opacity = fade(t, T.s2, T.s7);
  show('m1', t>=T.assim); $('m1t').textContent = typed(t, T.assim, T.assim+3.2, M1);
  show('r1', t>=T.s4 && t<T.setorR);
  show('m2', t>=T.setor); $('m2t').textContent = typed(t, T.setor, T.setor+1.3, M2);
  show('r2', t>=T.setorR);
  if(t>=T.setor){ show('m1', false); }
  show('m3', t>=T.tire); $('m3t').textContent = typed(t, T.tire, T.tire+1.8, M3);
  const corta = t>=T.tireR;
  document.querySelectorAll('.ar,.ol').forEach(e=>{ e.innerHTML = corta ? '<s>'+e.textContent+'</s>' : e.textContent; });
  if(t>=T.tire) show('m2', false);
  $('lbl').style.opacity = (t>=T.s2 && t<T.s7) || gancho ? 0.6 : 0;
  $('c7').style.opacity = fade(t, T.s7, T.conhece);
  $('share').style.opacity = fade(t, T.conhece, T.fim+0.3);
  $('cap').style.opacity = t>=T.fim-0.3 ? 0 : 1;
  $('endcard').style.opacity = t < T.fim-0.3 ? 0 : Math.min(1,(t-(T.fim-0.3))/0.6);
}
window.setTime=setTime; setTime(0);
</script></body></html>"""
html = (HTML.replace("__FACES__", faces).replace("__SYM_DARK__", SYM_DARK).replace("__SYM_LIGHT__", SYM_LIGHT).replace("__T__", json.dumps(T)))
Path(sys.argv[2]).write_text(html, encoding="utf-8"); print(sys.argv[2])
