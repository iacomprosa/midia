"""Semana 2 · Reel 1 — Fale com a IA em vez de digitar (primeiro passo). Gancho 4.1. setTime(t). Uso: s2_reel2.py tempos.json saida.html"""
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
FLOR = '<svg width="{s}" height="{s}" viewBox="0 0 40 40">' + "".join(f'<ellipse cx="20" cy="9" rx="4.2" ry="7" fill="{c}" transform="rotate({a} 20 20)"/>' for a,c in zip(range(0,360,45),["#7B5CFF","#9B5CFF","#B45CF5","#C85CE8","#B45CF5","#9B5CFF","#7B5CFF","#6A6CFF"])) + '</svg>'
MIC = '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3" fill="#fff"/><path d="M5.5 11a6.5 6.5 0 0013 0M12 17.5V21"/></svg>'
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
.tel{position:absolute;left:46px;right:46px;top:205px;height:315px;background:#fff;border-radius:24px;overflow:hidden;opacity:0;box-shadow:0 2px 0 rgba(16,43,63,.08)}
.lin{display:flex;align-items:center;gap:10px;padding:9px 12px;border-bottom:1px solid #F1ECE6}
.av{width:34px;height:34px;border-radius:50%;background:#E9E2DA;flex:none}
.bar{height:9px;border-radius:5px;background:#E9E2DA}
.hd{display:flex;align-items:center;gap:8px;padding:10px 12px;background:#0B5E6B;color:#fff;font-size:15px;font-weight:700}
.campo{position:absolute;left:0;right:0;bottom:0;display:flex;align-items:center;gap:8px;padding:9px 10px;background:#F6F2ED}
.campo .f{flex:1;height:30px;border-radius:15px;background:#fff;border:1px solid #E4DDD5}
.mic{width:38px;height:38px;border-radius:50%;background:#25B35A;display:flex;align-items:center;justify-content:center;flex:none}
.anel{position:absolute;border:3.5px solid #FF7A66;border-radius:50%;opacity:0}
.dedo{position:absolute;width:38px;height:38px;border-radius:50%;background:rgba(255,122,102,.35);border:3px solid #FF7A66;opacity:0}
.ondas{display:flex;gap:3px;align-items:center;height:24px}
.ondas i{display:block;width:3.5px;border-radius:2px;background:#0B5E6B}
.me{position:absolute;right:10px;display:flex;align-items:center;gap:8px;background:#D9F2EE;border-radius:14px 14px 4px 14px;padding:8px 10px;opacity:0}
.ia{position:absolute;left:10px;right:34px;background:#F4F0EB;border-radius:14px 14px 14px 4px;padding:8px 10px;font-size:12.5px;line-height:1.35;opacity:0}
#share{position:absolute;left:24px;right:24px;top:235px;opacity:0;display:flex;flex-direction:column;align-items:center;gap:14px;text-align:center}
#endcard{position:absolute;inset:0;background:#0B5E6B;opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;text-align:center;padding:30px}
</style></head><body><div id="stage">
<svg class="blob deco" style="top:0;right:0" width="66" height="64" viewBox="0 0 132 128"><path d="M34 0h98v104c-18 8-36-4-44-26C82 56 60 50 44 30 38 22 34 10 34 0z" fill="#FF7A66"/><path d="M62 0h70v62c-13 3-27-5-34-19C92 30 72 26 64 14 62 10 62 4 62 0z" fill="#0B5E6B"/></svg>
<svg class="blob deco" style="bottom:0;left:0" width="170" height="56" viewBox="0 0 170 56"><path d="M0 12c26-5 50 5 70 22 20 18 48 24 100 20v2H0z" fill="#0B5E6B"/></svg>
<div id="top"><img src="__SYM_DARK__" style="width:54px;height:54px;border-radius:12px"><div style="text-align:center"><div class="t" style="font-size:25px;line-height:.95;letter-spacing:-.4px"><span style="color:#0B5E6B">IA</span> com <span style="color:#FF7A66">Prosa</span></div><div style="font-size:12.5px;font-weight:600;line-height:1.1;margin-top:1px">IA em conversa simples.</div></div></div>
<div id="cap" class="t"></div>

<div class="cena" id="c1" style="top:200px;height:330px">
  <div style="position:relative;width:150px;height:150px;display:flex;align-items:center;justify-content:center">
    <div id="pulso" style="position:absolute;inset:0;border-radius:50%;background:#25B35A;opacity:.18"></div>
    <div class="mic" style="width:110px;height:110px">__MIC_BIG__</div>
  </div>
  <div class="ondas" id="ond0" style="height:46px;gap:5px">__ONDAS_BIG__</div>
</div>

<div class="tel" id="lista">
  <div style="padding:12px 12px 6px;font-size:18px" class="t">Conversas</div>
  __LINHAS__
  <div style="position:absolute;right:14px;bottom:14px;width:46px;height:46px;border-radius:50%;background:#fff;box-shadow:0 2px 6px rgba(16,43,63,.18);display:flex;align-items:center;justify-content:center">__FLOR__</div>
  <div class="anel" id="anel1" style="right:6px;bottom:6px;width:62px;height:62px"></div>
  <div class="dedo" id="dedo1" style="right:18px;bottom:18px"></div>
</div>

<div class="tel" id="chat">
  <div class="hd">__FLOR_S__ Meta AI</div>
  <div class="me" id="audio" style="bottom:62px"><svg width="14" height="14" viewBox="0 0 24 24" fill="#0B5E6B"><path d="M7 4v16l13-8z"/></svg><div class="ondas" style="height:18px">__ONDAS_FIX__</div><span style="font-size:11px;font-weight:700">0:04</span></div>
  <div class="ia" id="resp" style="bottom:110px">Para tirar o cheiro de mofo do guarda-roupa:<br>1. Tire tudo e deixe as portas abertas para arejar.<br>2. Limpe por dentro e seque bem.<br>3. Só guarde roupa bem seca.</div>
  <div class="campo" id="campo"><span style="font-size:22px;color:#0B5E6B;font-weight:700">+</span><div class="f"></div><div class="mic">__MIC_S__</div></div>
  <div class="campo" id="grav" style="opacity:0;background:#FFE9E4"><span style="width:10px;height:10px;border-radius:50%;background:#E0453A;flex:none"></span><span class="t" id="tempo" style="font-size:14px;width:34px">0:00</span><div class="ondas" id="ondg" style="flex:1;height:22px">__ONDAS_S__</div><div class="mic" style="transform:scale(1.25)">__MIC_S__</div></div>
  <div class="anel" id="anel2" style="right:2px;bottom:2px;width:54px;height:54px"></div>
  <div class="dedo" id="dedo2" style="right:10px;bottom:9px"></div>
</div>
<div class="lbl" id="lbl">Tela ilustrativa. Pode mudar um pouco no seu celular.</div>

<div class="cena" id="c6">
  <div class="card"><div class="t" style="font-size:13px;letter-spacing:1.5px;color:#0B5E6B">PERGUNTE HOJE, FALANDO</div>
  <div style="background:#0B5E6B;border-radius:20px 20px 20px 6px;padding:14px 16px;width:100%"><div class="t" style="font-size:21px;line-height:1.2;color:#fff">“Como tirar cheiro de mofo do guarda-roupa?”</div></div></div>
  <div class="card" id="atual" style="opacity:0;flex-direction:row;gap:10px;padding:10px 14px"><svg width="26" height="26" viewBox="0 0 48 48" fill="none" stroke="#FF7A66" stroke-width="4" stroke-linecap="round"><path d="M10 20a14 14 0 0125-6l4 4M38 28a14 14 0 01-25 6l-4-4M39 10v8h-8M9 38v-8h8"/></svg><div class="t" style="font-size:15px;text-align:left">Não achou o círculo?<br>Atualize o WhatsApp.</div></div>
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
function waves(sel, t, amp, on){ document.querySelectorAll(sel+' i').forEach((b,k)=>{ b.style.height = (on ? (4 + amp*Math.abs(Math.sin(t*8 + k*1.1))) : 4).toFixed(1)+'px'; }); }
function setTime(t){
  const gancho = t < T.laco;
  if(gancho) caption('<span class="hk">Não precisa<br><span class="c">digitar. Fale.</span></span>');
  else if(t<T.s2) caption('No fim, <span class="c">um teste</span>');
  else if(t<T.s3) caption('O círculo <span class="c">colorido</span>');
  else if(t<T.s4) caption('O microfone <span class="c">verde</span>');
  else if(t<T.s5) caption('Segure <span class="c">e fale</span>');
  else if(t<T.s6) caption('Ela <span class="c">responde</span>');
  else if(t<T.conhece) caption('Teste <span class="c">hoje</span>');
  else caption('Avise <span class="c">a família</span>');
  $('cap').style.top = gancho ? '66px' : '142px';
  $('top').style.opacity = t<T.laco-0.3 ? 0 : Math.min(1,(t-(T.laco-0.3))/0.4);
  $('c1').style.opacity = t<T.s2 ? Math.min(1,(T.s2-t)/0.35) : 0;
  $('pulso').style.transform = `scale(${(1+0.18*Math.abs(Math.sin(t*3))).toFixed(3)})`;
  waves('#ond0', t, 36, true);
  // lista de conversas + círculo
  $('lista').style.opacity = fade(t, T.s2, T.s3);
  const a1 = t>=T.circulo && t<T.s3; $('anel1').style.opacity = a1 ? 0.5+0.5*Math.abs(Math.sin(t*4)) : 0;
  $('dedo1').style.opacity = (t>=T.toque && t<T.s3) ? 1 : 0; $('dedo1').style.transform = `scale(${t>=T.toque && t<T.toque+0.3?0.8:1})`;
  // chat
  $('chat').style.opacity = fade(t, T.s3, T.s6);
  $('anel2').style.opacity = (t>=T.mic && t<T.s4) ? 0.5+0.5*Math.abs(Math.sin(t*4)) : 0;
  const grava = t>=T.s4 && t<T.soltou;
  $('grav').style.opacity = grava ? 1 : 0; $('campo').style.opacity = grava ? 0 : 1;
  $('dedo2').style.opacity = grava ? 1 : 0;
  const s = Math.max(0, Math.floor(t - T.s4)); $('tempo').textContent = '0:' + String(Math.min(s,59)).padStart(2,'0');
  waves('#ondg', t, 16, grava);
  $('audio').style.opacity = inn(t, T.soltou, 0.25);
  $('resp').style.opacity = inn(t, T.s5+0.8, 0.4);
  $('lbl').style.opacity = (t>=T.s2 && t<T.s6) ? 0.6 : 0;
  $('c6').style.opacity = fade(t, T.s6, T.conhece);
  $('atual').style.opacity = inn(t, T.atualize);
  $('share').style.opacity = fade(t, T.conhece, T.fim+0.3);
  $('cap').style.opacity = t>=T.fim-0.3 ? 0 : 1;
  $('endcard').style.opacity = t < T.fim-0.3 ? 0 : Math.min(1,(t-(T.fim-0.3))/0.6);
}
window.setTime=setTime; setTime(0);
</script></body></html>"""
linhas = "".join('<div class="lin"><div class="av"></div><div style="flex:1;display:flex;flex-direction:column;gap:6px"><div class="bar" style="width:%d%%"></div><div class="bar" style="width:%d%%;opacity:.6"></div></div></div>' % (w1, w2) for w1, w2 in [(55,80),(40,70),(62,58),(48,75),(35,64)])
ond_b = "".join('<i style="width:6px"></i>' for _ in range(13)); ond_s = "".join('<i></i>' for _ in range(14))
html = (HTML.replace("__FACES__", faces).replace("__SYM_DARK__", SYM_DARK).replace("__SYM_LIGHT__", SYM_LIGHT)
        .replace("__LINHAS__", linhas).replace("__FLOR__", FLOR.format(s=32)).replace("__FLOR_S__", FLOR.format(s=22))
        .replace("__MIC_BIG__", MIC.format(s=56)).replace("__MIC_S__", MIC.format(s=20))
        .replace("__ONDAS_FIX__", "".join(f'<i style="height:{h}px"></i>' for h in [5,9,14,8,16,11,6,13,15,7,10,5])).replace("__ONDAS_BIG__", ond_b).replace("__ONDAS_S__", ond_s).replace("__T__", json.dumps(T)))
Path(sys.argv[2]).write_text(html, encoding="utf-8"); print(sys.argv[2])
