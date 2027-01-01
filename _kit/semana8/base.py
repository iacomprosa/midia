import base64, json, sys
from pathlib import Path
K = Path("/home/claude/k"); F = K / "fonts"
def b64(p): return base64.b64encode(Path(p).read_bytes()).decode()
faces = "".join(
    [f"@font-face{{font-family:'Nunito';font-weight:{w};src:url(data:font/woff2;base64,{b64(F/'fontsource-nunito-5.3.0/package/files'/f'nunito-latin-{w}-normal.woff2')}) format('woff2');}}" for w in (800, 900)]
    + [f"@font-face{{font-family:'Nunito Sans';font-weight:{w};src:url(data:font/woff2;base64,{b64(F/'fontsource-nunito-sans-5.3.0/package/files'/f'nunito-sans-latin-{w}-normal.woff2')}) format('woff2');}}" for w in (400, 600, 700)])
SYM_DARK = "data:image/svg+xml;base64," + b64(K / "marca/logo_tile.svg")
SYM_LIGHT = "data:image/svg+xml;base64," + b64(K / "marca/simbolo_transparente.svg")
P,C,CR,N="#0B5E6B","#FF7A66","#FFF7EF","#102B3F"
CSS = """__FACES__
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
.num{width:64px;height:64px;border-radius:18px;background:#FF7A66;color:#fff;font-size:40px;display:flex;align-items:center;justify-content:center}
#chat{position:absolute;left:28px;right:28px;top:205px;height:315px;background:#fff;border-radius:22px;overflow:hidden;opacity:0;display:flex;flex-direction:column}
#chat .hd{display:flex;align-items:center;gap:8px;padding:9px 12px;background:#0B5E6B;color:#fff;font-size:14px;font-weight:700;flex:none}
#chat .hd i{width:24px;height:24px;border-radius:50%;background:conic-gradient(#5b8cff,#b05bff,#5b8cff);display:block}
#msgs{flex:1;padding:10px;display:flex;flex-direction:column;gap:7px;justify-content:flex-end;overflow:hidden}
#inp{flex:none;display:flex;align-items:center;gap:8px;padding:8px 10px;border-top:1px solid #eee}
#inp .box{flex:1;background:#F4F0EB;border-radius:16px;padding:7px 10px;font-size:12.5px;min-height:30px;color:#102B3F}
#inp .send{width:32px;height:32px;border-radius:50%;background:#25B35A;display:flex;align-items:center;justify-content:center;flex:none}
.me{align-self:flex-end;max-width:86%;background:#D9F2EE;border-radius:14px 14px 4px 14px;padding:7px 10px;font-size:13.5px;font-weight:600;line-height:1.3}
.ia{align-self:flex-start;max-width:92%;background:#F4F0EB;border-radius:14px 14px 14px 4px;padding:7px 10px;font-size:12.5px;line-height:1.35}
.ia b{font-weight:800}
.img{align-self:flex-start;background:#F4F0EB;border-radius:14px 14px 14px 4px;padding:6px;position:relative}
.img .tag{position:absolute;left:10px;bottom:10px;background:rgba(16,43,63,.75);color:#fff;font-size:8.5px;font-weight:700;border-radius:6px;padding:2px 6px}
#hook{position:absolute;left:30px;right:30px;top:200px;opacity:0;display:flex;justify-content:center}
#tap{position:absolute;width:34px;height:34px;border-radius:50%;background:rgba(255,122,102,.45);border:3px solid #FF7A66;opacity:0;pointer-events:none}
#share{position:absolute;left:24px;right:24px;top:235px;opacity:0;display:flex;flex-direction:column;align-items:center;gap:14px;text-align:center}
#endcard{position:absolute;inset:0;background:#0B5E6B;opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;text-align:center;padding:30px}
"""
TOP = """<svg class="blob deco" style="top:0;right:0" width="66" height="64" viewBox="0 0 132 128"><path d="M34 0h98v104c-18 8-36-4-44-26C82 56 60 50 44 30 38 22 34 10 34 0z" fill="#FF7A66"/><path d="M62 0h70v62c-13 3-27-5-34-19C92 30 72 26 64 14 62 10 62 4 62 0z" fill="#0B5E6B"/></svg>
<svg class="blob deco" style="bottom:0;left:0" width="170" height="56" viewBox="0 0 170 56"><path d="M0 12c26-5 50 5 70 22 20 18 48 24 100 20v2H0z" fill="#0B5E6B"/></svg>
<div id="top"><img src="__SYM_DARK__" style="width:54px;height:54px;border-radius:12px"><div style="text-align:center"><div class="t" style="font-size:25px;line-height:.95;letter-spacing:-.4px"><span style="color:#0B5E6B">IA</span> com <span style="color:#FF7A66">Prosa</span></div><div style="font-size:12.5px;font-weight:600;line-height:1.1;margin-top:1px">IA em conversa simples.</div></div></div>
<div id="cap" class="t"></div>"""
END = """<div id="share">
  <svg width="90" height="90" viewBox="0 0 48 48" fill="none" stroke="#0B5E6B" stroke-width="3" stroke-linejoin="round"><path d="M6 22L42 6 30 42l-6-14z"/><path d="M24 28L42 6" stroke="#FF7A66"/></svg>
  <div class="t" style="font-size:24px;line-height:1.15">Mande este vídeo<br><span style="color:#FF7A66">para a família.</span></div>
</div>
<div id="endcard">
  <img src="__SYM_LIGHT__" style="width:180px;height:180px">
  <div class="t" style="font-size:30px;line-height:1.1;color:#fff">Uma coisa por vez.<br><span style="color:#FF7A66">No seu ritmo.</span></div>
  <div class="t" style="font-size:17px;color:#FFF7EF;margin-top:6px"><span>IA</span> com <span style="color:#FF7A66">Prosa</span></div>
  <div style="font-size:12px;color:#FFF7EF;opacity:.85">Siga para aprender um pouco por semana.</div>
</div>"""
JSBASE = """const T = __T__;
const $ = id => document.getElementById(id);
const cap = $('cap');
function caption(h){ if(cap.dataset.h!==h){cap.innerHTML=h;cap.dataset.h=h;} }
function fade(t, a, b, d=0.35){ if(t<a||t>=b) return 0; return Math.min(1,(t-a)/d, (b-t)/d); }
function inn(t, a, d=0.4){ return t<a?0:Math.min(1,(t-a)/d); }
function typed(t, a, b, s){ if(t<a) return ''; const k=Math.min(s.length, Math.round(s.length*(t-a)/(b-a))); return s.slice(0,k); }
function show(id, on){ $(id).style.display = on ? '' : 'none'; }
function base(t, hookHtml){
  const gancho = t < T.laco;
  $('cap').style.top = gancho ? '66px' : '142px';
  $('top').style.opacity = t<T.laco-0.3 ? 0 : Math.min(1,(t-(T.laco-0.3))/0.4);
  $('share').style.opacity = fade(t, T.conhece, T.fim+0.3);
  $('cap').style.opacity = t>=T.fim-0.3 ? 0 : 1;
  $('endcard').style.opacity = t < T.fim-0.3 ? 0 : Math.min(1,(t-(T.fim-0.3))/0.6);
  if(gancho) caption('<span class="hk">'+hookHtml+'</span>');
  else if(t<T.s2) caption('Fique até <span class="c">o fim</span>');
  else if(t>=T.conhece) caption('Avise <span class="c">a família</span>');
  return gancho;
}
function tap(t, at, x, y){ const e=$('tap'); const d=t-at; if(d<0||d>0.7){e.style.opacity=0;return;} e.style.left=(x-17)+'px'; e.style.top=(y-17)+'px'; e.style.opacity=1-d/0.7; e.style.transform='scale('+(0.7+d)+')'; }
"""
def tree(w, snow=False):
    s = f'<svg width="{w}" height="{int(w*1.1)}" viewBox="0 0 100 110"><rect width="100" height="110" rx="8" fill="{"#DCEBF2" if snow else "#FBEADF"}"/>'
    if snow: s += '<rect x="62" y="10" width="30" height="34" rx="3" fill="#fff" stroke="#0B5E6B" stroke-width="2"/><circle cx="70" cy="20" r="2" fill="#9FB8C6"/><circle cx="82" cy="28" r="2" fill="#9FB8C6"/><circle cx="74" cy="36" r="2" fill="#9FB8C6"/><path d="M77 10v34M62 27h30" stroke="#0B5E6B" stroke-width="2"/>'
    s += '<path d="M42 12L68 50H56L74 78H10L28 50H16z" fill="#0B5E6B"/><rect x="37" y="78" width="10" height="12" fill="#102B3F"/><circle cx="34" cy="46" r="3.5" fill="#FF7A66"/><circle cx="52" cy="62" r="3.5" fill="#FF7A66"/><circle cx="30" cy="68" r="3.5" fill="#F2C14E"/><circle cx="46" cy="36" r="3" fill="#F2C14E"/><path d="M42 4l2.4 5 5.4.6-4 3.6 1.2 5.3L42 16l-5 2.5 1.2-5.3-4-3.6 5.4-.6z" fill="#F2C14E"/>'
    if not snow: s += '<rect x="14" y="88" width="18" height="14" rx="2" fill="#FF7A66"/><rect x="52" y="90" width="16" height="12" rx="2" fill="#F2C14E"/><rect x="34" y="92" width="14" height="10" rx="2" fill="#0B5E6B"/>'
    return s + '</svg>'
SEND = '<svg width="16" height="16" viewBox="0 0 24 24" fill="#fff"><path d="M3 20l18-8L3 4v6l12 2-12 2z"/></svg>'

def build(nome, T, body, js):
    html = ("<!DOCTYPE html><html lang='pt-BR'><head><meta charset='utf-8'><style>" + CSS + "</style></head><body><div id='stage'>" + TOP + body + END + "<div id='tap'></div></div><script>" + JSBASE + js + "\nwindow.setTime=setTime; setTime(0);</script></body></html>")
    html = html.replace("__FACES__", faces).replace("__SYM_DARK__", SYM_DARK).replace("__SYM_LIGHT__", SYM_LIGHT).replace("__T__", json.dumps(T))
    Path(nome).write_text(html, encoding="utf-8")

