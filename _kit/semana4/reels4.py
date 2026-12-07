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

TT = json.load(open("tempos.json"))
# ---------- Reel 1: desenho ----------
T = TT["s4_reel1_desenho"]
M1A = "imagine"; M1 = "imagine uma árvore de Natal enfeitada, com presentes embaixo"; M2 = "imagine uma árvore de Natal enfeitada, com neve na janela"
body1 = f"""<div id="hook"><div style="background:#fff;border-radius:22px;padding:10px;box-shadow:0 2px 0 rgba(16,43,63,.08);position:relative">{tree(230)}<div class="img"><span class="tag" style="position:absolute;left:8px;bottom:8px">Imagem feita por IA</span></div></div></div>
<div id="chat"><div class="hd"><i></i>Meta AI</div><div id="msgs">
 <div class="me" id="m1" style="display:none"></div>
 <div class="img" id="i1" style="display:none">{tree(150)}<span class="tag">Imagem feita por IA</span></div>
 <div class="me" id="m2" style="display:none"></div>
 <div class="img" id="i2" style="display:none">{tree(150, True)}<span class="tag">Imagem feita por IA</span></div>
</div><div id="inp"><div class="box" id="box"></div><div class="send">{SEND}</div></div></div>
<div class="lbl" id="lbl">Tela ilustrativa. Nos celulares, o botão da Meta AI pode mudar de lugar.</div>
<div class="cena" id="c7"><div class="card"><svg width="58" height="58" viewBox="0 0 48 48" fill="none" stroke="#0B5E6B" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="8" width="36" height="32" rx="4"/><circle cx="17" cy="19" r="4" stroke="#FF7A66"/><path d="M6 34l11-10 8 7 6-5 11 9"/></svg>
 <div class="t big">Detalhe estranho?<br>É normal.</div><div style="font-size:14px;font-weight:700;opacity:.75">Hoje, peça só um desenho.</div></div></div>"""
js1 = f"""const M1A={json.dumps(M1A)}, M1={json.dumps(M1)}, M2={json.dumps(M2)};
function setTime(t){{
  const g = base(t, 'Essa árvore?<br><span class="c">A IA desenhou.</span>');
  if(!g && t>=T.s2 && t<T.conhece){{
    if(t<T.s3) caption('Abra a conversa <span class="c">com a IA</span>');
    else if(t<T.s4) caption('Comece com: <span class="c">imagine</span>');
    else if(t<T.s5) caption('Descreva <span class="c">e envie</span>');
    else if(t<T.s6) caption('O desenho <span class="c">aparece</span>');
    else if(t<T.s7) caption('Peça <span class="c">de novo</span>');
    else caption('Peça um <span class="c">desenho hoje</span>');
  }}
  $('hook').style.opacity = t<T.s2 ? Math.min(1,(T.s2-t)/0.35) : 0;
  $('chat').style.opacity = fade(t, T.s2, T.s7);
  let box='';
  if(t>=T.s3 && t<T.s4) box=typed(t,T.s3+0.6,T.s3+1.8,M1A);
  else if(t>=T.s4 && t<T.toque) box=M1A+typed(t,T.assim,T.toque-0.4,M1.slice(M1A.length));
  else if(t>=T.s6 && t<T.assim2+3.6) box=typed(t,T.assim2,T.assim2+3.4,M2);
  $('box').textContent=box;
  show('m1', t>=T.toque); $('m1').textContent=M1;
  show('i1', t>=T.s5); show('m2', t>=T.assim2+3.6); $('m2').textContent=M2;
  show('i2', t>=T.assim2+5.0); if(t>=T.assim2+3.6) show('m1', false);
  tap(t, T.toque, 289, 500); if(t>=T.assim2+3.4 && t<T.assim2+4.1) tap(t, T.assim2+3.4, 289, 500);
  $('lbl').style.opacity = (t>=T.s2 && t<T.s7) ? 0.6 : 0;
  $('c7').style.opacity = fade(t, T.s7, T.conhece);
}}"""
build("r1.html", T, body1, js1)

# ---------- Reel 2: famoso falso ----------
T = TT["s4_reel2_famoso-falso"]
PERSON = '<svg width="{s}" height="{s}" viewBox="0 0 48 48"><circle cx="24" cy="17" r="9" fill="#5E7A8C"/><path d="M8 44c2-10 8-15 16-15s14 5 16 15z" fill="#5E7A8C"/></svg>'
PHONE = lambda inner, w=170, h=250: f'<div style="width:{w}px;height:{h}px;background:#102B3F;border-radius:26px;border:6px solid #fff;box-shadow:0 2px 0 rgba(16,43,63,.1);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;position:relative">{inner}</div>'
body2 = f"""<div id="hook">{PHONE(PERSON.format(s=96)+'<svg width="40" height="40" viewBox="0 0 24 24" fill="#fff"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M6 11a6 6 0 0012 0M12 17v4" stroke="#fff" stroke-width="2" fill="none"/></svg><div class="t" style="font-size:16px;color:#fff;background:#FF7A66;border-radius:12px;padding:6px 14px">Doe agora</div><div class="t" id="falso" style="position:absolute;top:92px;left:-28px;font-size:40px;color:#FF7A66;border:5px solid #FF7A66;border-radius:10px;padding:0 10px;transform:rotate(-14deg);background:rgba(255,247,239,.92);opacity:0">FALSO</div>', 190, 280)}</div>
<div class="cena" id="c2"><div style="display:flex;align-items:center;gap:14px">{PHONE(PERSON.format(s=70),110,170)}<svg width="46" height="30" viewBox="0 0 46 30"><path d="M2 15h36M28 5l12 10-12 10" stroke="#FF7A66" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>{PHONE(PERSON.format(s=70),110,170)}</div>
 <div class="card"><div class="t big">Parece de verdade.<br><span style="color:#FF7A66">Pode ser falso.</span></div></div></div>
<div class="cena" id="c3"><div class="num t">1</div><div class="card"><svg width="80" height="50" viewBox="0 0 80 50"><path d="M10 25c10-14 50-14 60 0-10 14-50 14-60 0z" fill="#FF7A66"/><path d="M10 25h60" stroke="#102B3F" stroke-width="3"/></svg><svg width="140" height="34" viewBox="0 0 140 34">{"".join(f'<rect x="{6+i*11}" y="{17-h/2}" width="6" height="{h}" rx="3" fill="#0B5E6B"/>' for i,h in enumerate([8,20,30,12,26,18,6,28,14,22,10,24]))}</svg><div class="t big">A fala não combina<br>com a boca</div></div></div>
<div class="cena" id="c4"><div class="num t">2</div><div class="card"><svg width="70" height="70" viewBox="0 0 48 48" fill="none" stroke="#0B5E6B" stroke-width="3" stroke-linecap="round"><circle cx="24" cy="26" r="16"/><path d="M24 16v10l7 5" stroke="#FF7A66"/><path d="M18 5h12"/></svg><div class="t big">"Só hoje!" "Doe agora!"<br><span style="color:#FF7A66">Pressa é sinal de golpe.</span></div></div></div>
<div class="cena" id="c5"><div class="num t">3</div><div class="card"><div style="display:flex;align-items:center;gap:12px"><div class="t" style="font-size:18px;color:#fff;background:#FF7A66;border-radius:12px;padding:8px 14px;position:relative">Doe agora<svg style="position:absolute;inset:0;margin:auto" width="100%" height="100%" viewBox="0 0 100 40" preserveAspectRatio="none"><path d="M5 5L95 35M95 5L5 35" stroke="#102B3F" stroke-width="4"/></svg></div></div><div class="t big">Não toque.<br>Não mande dinheiro.</div></div></div>
<div class="cena" id="c6"><div class="card"><svg width="80" height="80" viewBox="0 0 48 48" fill="none" stroke="#0B5E6B" stroke-width="3" stroke-linecap="round"><circle cx="20" cy="20" r="12"/><path d="M29 29l12 12" stroke="#FF7A66" stroke-width="4"/><path d="M15 20l4 4 7-8" stroke="#FF7A66"/></svg><div class="t big">Procure você mesmo<br>o canal oficial</div><div style="font-size:14px;font-weight:700;opacity:.75">e confira lá.</div></div></div>
<div class="lbl" id="lbl">Ilustração. Não representa nenhuma pessoa real.</div>"""
js2 = """function setTime(t){
  const g = base(t, 'Vídeo de famoso?<br><span class="c">Desconfie.</span>');
  if(!g && t>=T.s2 && t<T.conhece){
    if(t<T.s3) caption('Rosto e voz <span class="c">copiados</span>');
    else if(t<T.s4) caption('1. Repare <span class="c">na boca</span>');
    else if(t<T.s5) caption('2. Desconfie <span class="c">da pressa</span>');
    else if(t<T.s6) caption('3. Não toque, <span class="c">não pague</span>');
    else caption('Confira no <span class="c">canal oficial</span>');
  }
  $('hook').style.opacity = t<T.s2 ? Math.min(1,(T.s2-t)/0.35) : 0;
  $('falso').style.opacity = t<0.35 ? 0 : Math.min(1,(t-0.35)/0.25);
  $('falso').style.transform = 'rotate(-14deg) scale('+(t<0.35?1.6:Math.max(1,1.6-(t-0.35)*2.4))+')';
  $('c2').style.opacity = fade(t, T.s2, T.s3); $('c3').style.opacity = fade(t, T.s3, T.s4);
  $('c4').style.opacity = fade(t, T.s4, T.s5); $('c5').style.opacity = fade(t, T.s5, T.s6);
  $('c6').style.opacity = fade(t, T.s6, T.conhece);
  $('lbl').style.opacity = t<T.s3 ? 0.6 : 0;
}"""
build("r2.html", T, body2, js2)

# ---------- Reel 3: natal ----------
T = TT["s4_reel3_natal"]
M1 = "Escreva uma mensagem de Natal curta e carinhosa para o grupo da minha família."
M2 = "Mais curta, e fale da saudade de reunir todo mundo."
R1 = "<b>Mensagem de Natal</b><br>Querida família, neste Natal quero agradecer por cada momento que vivemos juntos neste ano. Que a nossa casa siga cheia de amor, paz e alegria. Um abraço apertado em cada um!"
R2 = "Família querida, que saudade de reunir todo mundo! Feliz Natal, com muito carinho."
body3 = f"""<div id="hook"><div class="card" style="align-items:flex-start;text-align:left;padding:16px 18px"><div class="t" style="font-size:16px;color:#0B5E6B">Rascunho da IA</div><div style="font-size:19px;font-weight:700;line-height:1.45">Família querida,<br>que saudade de reunir<br>todo mundo!<br>Feliz Natal, com muito carinho.</div></div></div>
<div id="chat"><div class="hd"><i></i>Meta AI</div><div id="msgs">
 <div class="me" id="m1" style="display:none"></div><div class="ia" id="r1" style="display:none">{R1}</div>
 <div class="me" id="m2" style="display:none"></div><div class="ia" id="r2" style="display:none">{R2}</div>
</div><div id="inp"><div class="box" id="box"></div><div class="send">{SEND}</div></div></div>
<div class="lbl" id="lbl">Conversa ilustrativa, não é print real.</div>
<div class="cena" id="c6"><div class="card" style="align-items:flex-start;text-align:left;padding:16px 18px"><div class="t" style="font-size:15px;color:#0B5E6B">Mensagem para a família</div><div style="font-size:19px;font-weight:700;line-height:1.45"><span id="w1">Família querida</span>,<br>que saudade de reunir<br>todo mundo!<br>Feliz Natal, com muito carinho.</div></div><div style="font-size:12px;font-weight:700;opacity:.7">Com os seus nomes e apelidos.</div></div>
<div class="cena" id="c7"><div class="card"><svg width="64" height="64" viewBox="0 0 48 48" fill="none" stroke="#FF7A66" stroke-width="3" stroke-linejoin="round"><path d="M24 39S8 29 8 18a8 8 0 0 1 16-3 8 8 0 0 1 16 3c0 11-16 21-16 21z"/></svg><div class="t big">O rascunho é dela.<br><span style="color:#FF7A66">O carinho é seu.</span></div></div></div>"""
js3 = f"""const M1={json.dumps(M1)}, M2={json.dumps(M2)};
function setTime(t){{
  const g = base(t, 'Mensagem de Natal?<br><span class="c">A IA ajuda.</span>');
  if(!g && t>=T.s2 && t<T.conhece){{
    if(t<T.s3) caption('Abra a conversa <span class="c">com a IA</span>');
    else if(t<T.s4) caption('Diga <span class="c">para quem é</span>');
    else if(t<T.s5) caption('O rascunho <span class="c">aparece</span>');
    else if(t<T.s6) caption('Peça <span class="c">o ajuste</span>');
    else if(t<T.s7) caption('Deixe com <span class="c">a sua cara</span>');
    else caption('O carinho <span class="c">é seu</span>');
  }}
  $('hook').style.opacity = t<T.s2 ? Math.min(1,(T.s2-t)/0.35) : 0;
  $('chat').style.opacity = fade(t, T.s2, T.s6);
  let box='';
  if(t>=T.assim && t<T.assim+4.4) box=typed(t,T.assim,T.assim+4.2,M1);
  else if(t>=T.ajuste && t<T.ajuste+3.2) box=typed(t,T.ajuste,T.ajuste+3.0,M2);
  $('box').textContent=box;
  show('m1', t>=T.assim+4.4); $('m1').textContent=M1; show('r1', t>=T.s4);
  show('m2', t>=T.ajuste+3.2); $('m2').textContent=M2; show('r2', t>=T.ajuste+4.4);
  if(t>=T.ajuste+3.2){{ show('m1', false); show('r1', false); }}
  tap(t, T.assim+4.3, 289, 500); if(t>=T.ajuste+3.1 && t<T.ajuste+3.8) tap(t, T.ajuste+3.1, 289, 500);
  $('lbl').style.opacity = (t>=T.s2 && t<T.s6) ? 0.6 : 0;
  $('c6').style.opacity = fade(t, T.s6, T.s7);
  const sw = t>=T.s6+3.0;
  $('w1').innerHTML = sw ? '<span style="color:#FF7A66;text-decoration:underline">Minha gente querida</span>' : 'Família querida';
  $('c7').style.opacity = fade(t, T.s7, T.conhece);
}}"""
build("r3.html", T, body3, js3)
print("ok")
