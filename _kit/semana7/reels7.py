exec(open("base.py").read())
from capas7 import CROCHE, VIOLAO, VASO, CARTA, ER, CHK
TT = json.load(open("tempos.json"))
LBL_C = "Conversa ilustrativa, não é print real."
LBL_T = "Tela ilustrativa."
def chatbox(inner): return f'<div id="chat"><div class="hd"><i></i>Meta AI</div><div id="msgs">{inner}</div><div id="inp"><div class="box" id="box"></div><div class="send">{SEND}</div></div></div>'
STAR='<svg width="22" height="22" viewBox="0 0 24 24"><path d="M12 2l2.6 6.9L22 9.3l-5.8 4.6L18.2 21 12 17l-6.2 4 2-7.1L2 9.3l7.4-.4z" fill="#FF7A66"/></svg>'
SELO = lambda i, s, pos, size=34: f'<div class="t" id="{i}" style="position:absolute;{pos};font-size:{size}px;color:#FF7A66;border:5px solid #FF7A66;border-radius:10px;padding:0 10px;transform:rotate(-12deg);background:rgba(255,247,239,.96);opacity:0">{s}</div>'
CHAT2 = lambda r1, r2: chatbox('<div class="me" id="m1" style="display:none"></div><div class="ia" id="r1" style="display:none">'+r1+'</div><div class="me" id="m2" style="display:none"></div><div class="ia" id="r2" style="display:none">'+r2+'</div>')

# ---------- Reel 1: corrigir ----------
T = TT["s7_reel1_corrigir"]
M1a = "Corrija os erros desta mensagem:"; TXT = " oi lucia, agente vai ai no domingo. voces vão esta em casa?"
M2 = "Corrija, mas mantenha o meu jeito de falar."
R1 = "Oi, Lúcia, nós vamos aí no domingo. Vocês estarão em casa?"
R2 = "Oi, Lúcia! A gente vai aí no domingo. Vocês vão estar em casa?"
body1 = f"""<div id="hook"><div style="position:relative;width:280px"><div style="background:#D9F2EE;border-radius:20px 20px 5px 20px;padding:18px 20px;font-size:23px;font-weight:700;line-height:1.6"><div id="certo">Oi, Lúcia! A gente vai aí no domingo. Vocês vão estar em casa?</div><div id="err">Oi {ER("lucia")}, {ER("agente")} vai {ER("ai")} no domingo. {ER("voces")} vão {ER("esta")} em casa?</div></div>{SELO('selo','CORRIGIDO','top:158px;left:34px')}</div></div>
{CHAT2(R1,R2)}
<div class="lbl" id="lbl">{LBL_C}</div>"""
js1 = f"""const M1a={json.dumps(M1a)}, TXT={json.dumps(TXT)}, M2={json.dumps(M2)};
function setTime(t){{
  const g = base(t, 'Escrever errado?<br><span class="c">A IA corrige.</span>');
  if(!g && t>=T.s2 && t<T.conhece){{
    if(t<T.s3) caption('Abra <span class="c">a conversa</span>');
    else if(t<T.s4) caption('Peça <span class="c">a correção</span>');
    else if(t<T.s5) caption('Coloque <span class="c">o seu texto</span>');
    else if(t<T.s6) caption('Leia <span class="c">antes de usar</span>');
    else caption('O truque: <span class="c">do seu jeito</span>');
  }}
  $('hook').style.opacity = t<T.s2 ? Math.min(1,(T.s2-t)/0.35) : 0;
  show('err', t<2.2); show('certo', t>=2.2);
  $('selo').style.opacity = t<2.2 ? 0 : Math.min(1,(t-2.2)/0.25);
  $('selo').style.transform = 'rotate(-12deg) scale('+(t<2.2?1.6:Math.max(1,1.6-(t-2.2)*2.4))+')';
  $('chat').style.opacity = fade(t, T.s2, T.conhece);
  let box='';
  if(t>=T.escreva && t<T.texto) box=typed(t,T.escreva,T.escreva+2.4,M1a);
  else if(t>=T.texto && t<T.envie+0.4) box=M1a+typed(t,T.texto,T.envie-0.2,TXT);
  else if(t>=T.truque && t<T.truque+3.8) box=typed(t,T.truque,T.truque+3.5,M2);
  $('box').textContent=box;
  $('m1').textContent=M1a+TXT; $('m2').textContent=M2;
  show('m1', t>=T.envie+0.4); show('r1', t>=T.s5+0.6);
  show('m2', t>=T.truque+3.8); show('r2', t>=T.cara);
  if(t<T.s6) tap(t, T.envie+0.3, 289, 500); else tap(t, T.truque+3.7, 289, 500);
  $('lbl').style.opacity = (t>=T.s2 && t<T.conhece) ? 0.6 : 0;
}}"""
build("r1.html", T, body1, js1)
json.dump({"dur":T["total"],"chamada":[],"taps":[T["envie"]+.3,T["truque"]+3.7],"tipos":[[T["escreva"],T["escreva"]+2.4,32],[T["texto"],T["envie"]-.2,45],[T["truque"],T["truque"]+3.5,40]],"envio":[T["envie"]+.4,T["truque"]+3.8],"resposta":[2.2,T["s5"]+.6,T["cara"]],"cenas":[T["laco"],T["s2"],T["conhece"]],"final":T["fim"]},open("ev_r1.json","w"))

# ---------- Reel 2: IPVA ----------
T = TT["s7_reel2_ipva"]
PHONE = lambda inner, w=190, h=280: f'<div style="width:{w}px;height:{h}px;background:#102B3F;border-radius:26px;border:6px solid #fff;box-shadow:0 2px 0 rgba(16,43,63,.1);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;position:relative">{inner}</div>'
CAR = '<svg width="100" height="54" viewBox="0 0 86 46"><path d="M6 30c0-7 4-9 12-10l9-12c2-3 4-4 8-4h18c4 0 7 1 9 4l8 11c8 1 11 4 11 11v4H6z" fill="#FFF7EF"/><path d="M27 19l6-9h9v9zM46 10h9c2 0 3 1 4 2l5 7H46z" fill="#0B5E6B"/><circle cx="23" cy="35" r="8" fill="#FF7A66"/><circle cx="63" cy="35" r="8" fill="#FF7A66"/></svg>'
CARP = CAR.replace('fill="#FFF7EF"','fill="#0B5E6B"',1).replace('<path d="M27 19l6-9h9v9zM46 10h9c2 0 3 1 4 2l5 7H46z" fill="#0B5E6B"/>','<path d="M27 19l6-9h9v9zM46 10h9c2 0 3 1 4 2l5 7H46z" fill="#fff"/>')
SUB = 'style="font-size:14px;font-weight:700;opacity:.8"'
body2 = f"""<div id="hook" style="padding-top:8px">{PHONE(CAR+'<div style="background:#FFF7EF;color:#102B3F;font-size:16px;font-weight:700;padding:8px 11px;border-radius:14px 14px 14px 4px;line-height:1.3">IPVA com desconto!<br><span style="color:#0B5E6B;text-decoration:underline">Pague aqui</span></div>'+SELO('falso','GOLPE','top:210px;left:-26px',36))}</div>
<div class="cena" id="c2"><div style="width:270px;background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 2px 0 rgba(16,43,63,.1);position:relative">
  <div style="background:#E6E1DA;padding:9px 12px"><div style="background:#fff;border-radius:12px;padding:5px 10px;font-size:13px;font-weight:700">ipva-com-desconto...</div></div>
  <div style="padding:14px;display:flex;flex-direction:column;align-items:center;gap:9px"><div class="t" style="font-size:17px;color:#0B5E6B">Governo do Estado</div>{CARP}<div class="t" style="font-size:19px">IPVA 2027</div><div id="cob" class="t" style="background:#0B5E6B;color:#fff;font-size:15px;border-radius:10px;padding:7px 18px">Pagar com Pix</div></div></div>
  <div class="t" id="pf" style="background:#FF7A66;color:#fff;font-size:18px;border-radius:10px;padding:5px 14px;opacity:0">Página falsa</div></div>
<div class="cena" id="c3"><div class="num t">1</div><div class="card"><div style="background:#F4F0EB;border-radius:14px 14px 14px 4px;padding:9px 14px;font-size:16px;font-weight:700">Seu IPVA: <span style="color:#0B5E6B;text-decoration:underline">clique no link</span></div><div class="t big">Link por mensagem</div></div>
 <div class="card" id="anu" style="flex-direction:row;justify-content:center"><div class="t" style="background:#FF7A66;color:#fff;font-size:13px;border-radius:7px;padding:3px 9px">Anúncio</div><div class="t big">ou por anúncio</div></div></div>
<div class="cena" id="c4"><div class="num t">2</div><div class="card"><div class="t" style="font-size:44px;line-height:1;color:#FF7A66">-50%</div><div class="t big">Desconto grande demais</div></div>
 <div class="card" id="ame"><div class="t big">ou ameaça</div><div {SUB}>"Pague já ou perde o carro!"</div></div></div>
<div class="cena" id="c5"><div class="num t">3</div><div class="card"><div class="t" style="font-size:16px;color:#0B5E6B">Confirmar Pix</div><div style="width:100%;background:#F4F0EB;border-radius:12px;padding:10px 14px;text-align:left"><div style="font-size:13px;font-weight:600;opacity:.75">Para</div><div class="t" style="font-size:19px">Nome desconhecido <span style="color:#FF7A66">?</span></div></div><div class="t big">Pessoa ou<br>empresa qualquer</div></div></div>
<div class="cena" id="c6"><div class="card" style="flex-direction:row;justify-content:center;gap:12px"><svg width="38" height="38" viewBox="0 0 48 48" fill="none" stroke="#FF7A66" stroke-width="6" stroke-linecap="round"><circle cx="24" cy="24" r="19"/><path d="M11 37L37 11"/></svg><div class="t big">Não toque no link.</div></div>
 <div class="card" id="dig"><div style="width:100%;background:#F4F0EB;border-radius:14px;padding:9px 12px;font-size:16px;font-weight:700">site do seu estado<span class="t" id="gov" style="color:#fff;background:#0B5E6B;border-radius:7px;padding:2px 7px;margin-left:5px;opacity:0">.gov.br</span></div><div class="t" style="font-size:17px">Digite você o endereço.</div></div>
 <div class="card" id="pixok"><div class="t" style="font-size:17px">Pix, só depois de <span style="color:#FF7A66">conferir o nome.</span></div></div></div>
<div class="lbl" id="lbl">{LBL_T}</div>"""
js2 = """function setTime(t){
  const g = base(t, 'IPVA por mensagem?<br><span class="c">Pode ser golpe.</span>');
  if(!g && t>=T.s2 && t<T.conhece){
    if(t<T.s3) caption('Copiam a página<br><span class="c">do governo</span>');
    else if(t<T.s4) caption('1. Link <span class="c">ou anúncio</span>');
    else if(t<T.s5) caption('2. Desconto <span class="c">ou ameaça</span>');
    else if(t<T.s6) caption('3. Pix para<br><span class="c">desconhecido</span>');
    else caption('Digite você <span class="c">o endereço</span>');
  }
  $('hook').style.opacity = t<T.s2 ? Math.min(1,(T.s2-t)/0.35) : 0;
  $('falso').style.opacity = t<2.9 ? 0 : Math.min(1,(t-2.9)/0.25);
  $('falso').style.transform = 'rotate(-14deg) scale('+(t<2.9?1.6:Math.max(1,1.6-(t-2.9)*2.4))+')';
  $('c2').style.opacity = fade(t, T.s2, T.s3); $('pf').style.opacity = inn(t, T.cobranca);
  $('c3').style.opacity = fade(t, T.s3, T.s4); $('anu').style.opacity = inn(t, T.anuncio);
  $('c4').style.opacity = fade(t, T.s4, T.s5); $('ame').style.opacity = inn(t, T.ameaca);
  $('c5').style.opacity = fade(t, T.s5, T.s6);
  $('c6').style.opacity = fade(t, T.s6, T.conhece); $('dig').style.opacity = inn(t, T.digite); $('gov').style.opacity = inn(t, T.gov); $('pixok').style.opacity = inn(t, T.pix);
  $('lbl').style.opacity = (t>=T.s2 && t<T.s6) ? 0.6 : 0;
}"""
build("r2.html", T, body2, js2)
json.dump({"dur":T["total"],"chamada":[],"taps":[2.9],"tipos":[],"envio":[],"resposta":[0.2,T["gov"]],"cenas":[T["laco"],T["s2"],T["s3"],T["s4"],T["s5"],T["s6"],T["conhece"]],"final":T["fim"]},open("ev_r2.json","w"))

# ---------- Reel 3: passatempo ----------
T = TT["s7_reel3_novo-passatempo"]
M1 = "Quero aprender crochê do zero. Monte um plano para uma semana."
M2 = "Só três dias, 20 minutos por dia."
R1 = "<b>Crochê em uma semana</b><br>Seg: separar linha e agulha.<br>Ter: fazer o nó inicial.<br>Qua: treinar correntinhas.<br>Qui: ponto baixo.<br>Sex: repetir a carreira.<br>Sáb: um quadradinho.<br>Dom: descanso."
R2 = "<b>3 dias, 20 minutos</b><br>Dia 1: nó e correntinhas.<br>Dia 2: ponto baixo.<br>Dia 3: um quadradinho."
body3 = f"""<div id="hook"><div style="display:flex;flex-direction:column;align-items:center;gap:16px;padding-top:20px"><div style="display:flex;gap:10px">{CARTA(CROCHE,"crochê")}{CARTA(VIOLAO,"violão")}{CARTA(VASO,"jardim")}</div><div class="card" style="flex-direction:row;justify-content:center;gap:8px;width:auto;padding:12px 18px">{STAR}<span class="t" style="font-size:19px">Plano para uma semana</span></div></div></div>
{CHAT2(R1,R2)}
<div class="lbl" id="lbl">{LBL_C}</div>
<div class="cena" id="c6"><div style="display:flex;gap:10px">{CARTA(VIOLAO,"violão")}{CARTA(CROCHE.replace(CROCHE, '<svg width="60" height="60" viewBox="0 0 48 48"><rect x="4" y="13" width="40" height="28" rx="6" fill="#0B5E6B"/><path d="M16 13l3-6h10l3 6z" fill="#0B5E6B"/><circle cx="24" cy="27" r="9" fill="#FFF7EF"/><circle cx="24" cy="27" r="5" fill="#FF7A66"/></svg>'),"fotografia")}{CARTA(VASO,"jardim")}</div>
 <div class="card" id="um"><div class="t big">Escolha um só.<br><span style="color:#FF7A66">Comece devagar.</span></div></div></div>"""
js3 = f"""const M1={json.dumps(M1)}, M2={json.dumps(M2)};
function setTime(t){{
  const g = base(t, 'Quer aprender algo novo?<br><span class="c">Peça um plano.</span>');
  if(!g && t>=T.s2 && t<T.conhece){{
    if(t<T.s3) caption('Abra <span class="c">a conversa</span>');
    else if(t<T.s4) caption('Diga <span class="c">o que quer</span>');
    else if(t<T.s5) caption('O plano <span class="c">aparece</span>');
    else if(t<T.s6) caption('Peça <span class="c">no seu ritmo</span>');
    else caption('Escolha <span class="c">um só</span>');
  }}
  $('hook').style.opacity = t<T.s2 ? Math.min(1,(T.s2-t)/0.35) : 0;
  $('chat').style.opacity = fade(t, T.s2, T.s6);
  let box='';
  if(t>=T.assim && t<T.assim+5.0) box=typed(t,T.assim,T.assim+4.7,M1);
  else if(t>=T.ajuste && t<T.ajuste+3.2) box=typed(t,T.ajuste,T.ajuste+2.9,M2);
  $('box').textContent=box;
  $('m1').textContent=M1; $('m2').textContent=M2;
  show('m1', t>=T.assim+5.0 && t<T.ajuste+3.2); show('r1', t>=T.s4+0.6 && t<T.ajuste+3.2);
  show('m2', t>=T.ajuste+3.2); show('r2', t>=T.refaz);
  if(t<T.s5) tap(t, T.assim+4.9, 289, 500); else tap(t, T.ajuste+3.1, 289, 500);
  $('lbl').style.opacity = (t>=T.s2 && t<T.s6) ? 0.6 : 0;
  $('c6').style.opacity = fade(t, T.s6, T.conhece); $('um').style.opacity = inn(t, T.escolha);
}}"""
build("r3.html", T, body3, js3)
json.dump({"dur":T["total"],"chamada":[],"taps":[T["assim"]+4.9,T["ajuste"]+3.1],"tipos":[[T["assim"],T["assim"]+4.7,44],[T["ajuste"],T["ajuste"]+2.9,28]],"envio":[T["assim"]+5.0,T["ajuste"]+3.2],"resposta":[0.2,T["s4"]+.6,T["refaz"]],"cenas":[T["laco"],T["s2"],T["s6"],T["conhece"]],"final":T["fim"]},open("ev_r3.json","w"))
print("ok")
