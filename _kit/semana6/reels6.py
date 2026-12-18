exec(open("base.py").read())
TT = json.load(open("tempos.json"))
LBL_C = "Conversa ilustrativa, não é print real."
LBL_T = "Tela ilustrativa."
def chatbox(inner): return f'<div id="chat"><div class="hd"><i></i>Meta AI</div><div id="msgs">{inner}</div><div id="inp"><div class="box" id="box"></div><div class="send">{SEND}</div></div></div>'
STAR='<svg width="22" height="22" viewBox="0 0 24 24"><path d="M12 2l2.6 6.9L22 9.3l-5.8 4.6L18.2 21 12 17l-6.2 4 2-7.1L2 9.3l7.4-.4z" fill="#FF7A66"/></svg>'
LINES = lambda ws, cor="#C9D3D9": "".join(f'<div style="height:7px;border-radius:4px;background:{cor};width:{w}%"></div>' for w in ws)

# ---------- Reel 1: resumo ----------
T = TT["s6_reel1_resumo"]
M1a="Resuma em três linhas:"; COLADO=" Querida família, passando para avisar sobre a festa de fim de ano. Vai ser no sábado, às 19h, na casa da tia Lúcia..."
M2="Agora em tópicos"
R1="<b>Resumo</b><br>A festa é no sábado, às 19h.<br>É na casa da tia Lúcia.<br>Cada um leva um prato."
R2="• Sábado, 19h<br>• Casa da tia Lúcia<br>• Cada um leva um prato"
LONGA = f'<div style="width:100%;background:#fff;border-radius:16px 16px 16px 4px;padding:12px 14px;display:flex;flex-direction:column;gap:6px">{LINES((100,94,100,88,97,100,91,100,86,98,100,72))}</div>'
body1 = f"""<div id="hook"><div style="position:relative;width:240px">{LONGA}<div class="t" id="selo" style="position:absolute;top:70px;left:30px;font-size:36px;color:#FF7A66;border:5px solid #FF7A66;border-radius:10px;padding:0 10px;transform:rotate(-12deg);background:rgba(255,247,239,.94);opacity:0">RESUMO</div></div></div>
{chatbox('<div class="me" id="m1" style="display:none"></div><div class="ia" id="r1" style="display:none">'+R1+'</div><div class="me" id="m2" style="display:none"></div><div class="ia" id="r2" style="display:none">'+R2+'</div>')}
<div class="cena" id="c3"><div style="position:relative;width:250px">{LONGA}
 <div id="menu" style="position:absolute;right:-6px;top:40px;background:#102B3F;border-radius:14px;padding:6px;display:flex;flex-direction:column;gap:2px;opacity:0">
  <div style="color:#fff;font-size:14px;font-weight:700;padding:6px 14px;opacity:.7">Responder</div>
  <div id="copiar" style="color:#fff;font-size:14px;font-weight:800;padding:6px 14px;border-radius:10px">Copiar</div>
  <div style="color:#fff;font-size:14px;font-weight:700;padding:6px 14px;opacity:.7">Encaminhar</div></div></div></div>
<div class="lbl" id="lbl">{LBL_C}</div>"""
js1 = f"""const M1a={json.dumps(M1a)}, COL={json.dumps(COLADO)}, M2={json.dumps(M2)};
function setTime(t){{
  const g = base(t, 'Mensagem comprida?<br><span class="c">A IA resume.</span>');
  if(!g && t>=T.s2 && t<T.conhece){{
    if(t<T.s3) caption('Abra a conversa <span class="c">com a IA</span>');
    else if(t<T.s4) caption('Segure <span class="c">e copie</span>');
    else if(t<T.s5) caption('Peça <span class="c">um resumo</span>');
    else if(t<T.s6) caption('O resumo <span class="c">aparece</span>');
    else caption('O truque: <span class="c">em tópicos</span>');
  }}
  $('hook').style.opacity = t<T.s2 ? Math.min(1,(T.s2-t)/0.35) : 0;
  $('selo').style.opacity = t<1.2 ? 0 : Math.min(1,(t-1.2)/0.25);
  $('selo').style.transform = 'rotate(-12deg) scale('+(t<1.2?1.6:Math.max(1,1.6-(t-1.2)*2.4))+')';
  $('chat').style.opacity = Math.max(fade(t, T.s2, T.s3), fade(t, T.s4, T.conhece));
  $('c3').style.opacity = fade(t, T.s3, T.s4);
  $('menu').style.opacity = inn(t, T.s3+1.6, 0.25);
  $('copiar').style.background = t>=T.copiar ? '#FF7A66' : 'transparent';
  let box='';
  if(t>=T.escreva && t<T.colar) box=typed(t,T.escreva,T.escreva+1.6,M1a);
  else if(t>=T.colar && t<T.envie) box=M1a+COL;
  else if(t>=T.topicos && t<T.topicos+1.6) box=typed(t,T.topicos,T.topicos+1.4,M2);
  $('box').textContent=box;
  $('m1').textContent=M1a+COL.slice(0,48)+'...'; $('m2').textContent=M2;
  show('m1', t>=T.envie && t<T.topicos+1.6); show('r1', t>=T.s5 && t<T.topicos+1.6);
  show('m2', t>=T.topicos+1.6); show('r2', t>=T.topicos+2.6);
  if(t>=T.s3+1.0 && t<T.s3+1.8) tap(t, T.s3+1.0, 180, 300);
  else if(t>=T.copiar-0.1 && t<T.copiar+0.6) tap(t, T.copiar-0.1, 230, 330);
  else if(t>=T.envie-0.1 && t<T.envie+0.6) tap(t, T.envie-0.1, 289, 500);
  else tap(t, T.topicos+1.5, 289, 500);
  $('lbl').style.opacity = (t>=T.s2 && t<T.conhece) ? 0.6 : 0;
}}"""
build("r1.html", T, body1, js1)
json.dump({"dur":T["total"],"chamada":[],"taps":[T["s3"]+1.0,T["copiar"]-0.1,T["envie"]-0.1,T["topicos"]+1.5],"tipos":[[T["escreva"],T["escreva"]+1.6,22],[T["topicos"],T["topicos"]+1.4,16]],"envio":[T["envie"],T["topicos"]+1.6],"resposta":[1.2,T["s5"],T["topicos"]+2.6],"cenas":[T["laco"],T["s2"],T["s3"],T["s4"],T["conhece"]],"final":T["fim"]},open("ev_r1.json","w"))

# ---------- Reel 2: falsa central ----------
T = TT["s6_reel2_falsa-central"]
PHONE = lambda inner, w=170, h=250: f'<div style="width:{w}px;height:{h}px;background:#102B3F;border-radius:26px;border:6px solid #fff;box-shadow:0 2px 0 rgba(16,43,63,.1);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;position:relative">{inner}</div>'
BUB = lambda s: f'<div style="background:#FFF7EF;color:#102B3F;font-size:15px;font-weight:700;padding:7px 11px;border-radius:14px 14px 14px 4px;line-height:1.25">{s}</div>'
BTN = lambda cor, rot: f'<div style="width:52px;height:52px;border-radius:50%;background:{cor};display:flex;align-items:center;justify-content:center"><svg width="28" height="28" viewBox="0 0 24 24" style="transform:rotate({rot}deg)"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11 11 0 0 0 3.6.6 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1 11 11 0 0 0 .6 3.6 1 1 0 0 1-.25 1z" fill="#fff"/></svg></div>'
RING = '<div class="b" style="color:#FFF7EF;font-size:13px;font-weight:700;opacity:.8">Chamada recebida</div><div class="t" style="color:#fff;font-size:30px">Banco</div>'
body2 = f"""<div id="hook">{PHONE(RING+BUB('Diga o código<br>que chegou.')+'<div class="t" id="falso" style="position:absolute;top:205px;left:-26px;font-size:36px;color:#FF7A66;border:5px solid #FF7A66;border-radius:10px;padding:0 10px;transform:rotate(-14deg);background:rgba(255,247,239,.94);opacity:0">GOLPE</div>', 190, 280)}</div>
<div class="cena" id="c2">{PHONE(RING+'<div class="b" style="color:#FFF7EF;font-size:15px;font-weight:700">0800 000 0000</div><div id="pf" class="t" style="background:#FF7A66;color:#fff;font-size:15px;border-radius:8px;padding:3px 10px;opacity:0">Pode ser falso</div><div style="display:flex;gap:34px;margin-top:6px">'+BTN('#E5484D',135)+BTN('#25B35A',0)+'</div>', 190, 290)}</div>
<div class="cena" id="c3"><div class="num t">1</div><div class="card"><svg width="70" height="70" viewBox="0 0 48 48" fill="none" stroke="#0B5E6B" stroke-width="3" stroke-linecap="round"><circle cx="24" cy="26" r="17"/><path d="M24 16v10l6 4"/><path d="M40 6v8M40 18v1" stroke="#FF7A66" stroke-width="4"/></svg><div class="t big">Susto e pressa</div><div style="font-size:14px;font-weight:700;opacity:.75">"Compra estranha. É urgente!"</div></div></div>
<div class="cena" id="c4"><div class="num t">2</div><div class="card"><svg width="70" height="70" viewBox="0 0 48 48" fill="none" stroke="#0B5E6B" stroke-width="3" stroke-linejoin="round"><rect x="9" y="21" width="30" height="21" rx="4"/><path d="M16 21v-6a8 8 0 0 1 16 0v6"/><path d="M17 31h0M24 31h0M31 31h0" stroke="#FF7A66" stroke-width="5" stroke-linecap="round"/></svg><div class="t big">Pedem senha<br>ou código</div><div style="font-size:14px;font-weight:700;opacity:.75">"Diga o código que chegou."</div></div></div>
<div class="cena" id="c5"><div class="num t">3</div><div class="card"><div style="position:relative;display:inline-block"><svg width="80" height="70" viewBox="0 0 52 44" fill="none" stroke="#0B5E6B" stroke-width="3" stroke-linejoin="round"><rect x="4" y="4" width="44" height="34" rx="5"/><circle cx="26" cy="21" r="8"/><path d="M26 13v3M26 26v3M18 21h3M31 21h3"/><path d="M10 38v4M42 38v4"/></svg><svg style="position:absolute;inset:0" width="80" height="70" viewBox="0 0 80 70"><path d="M6 6L74 64M74 6L6 64" stroke="#FF7A66" stroke-width="6" stroke-linecap="round"/></svg></div><div class="t big">"Conta segura"?<br><span style="color:#FF7A66">Golpe.</span></div><div id="np" style="font-size:14px;font-weight:700;opacity:.75">Banco não pede isso.</div></div></div>
<div class="cena" id="c6"><div class="card" style="flex-direction:row;justify-content:center;gap:14px">{BTN('#E5484D',135)}<div class="t big" style="text-align:left">Desligue.</div></div>
 <div class="card" id="verso"><div style="width:190px;height:110px;border-radius:12px;background:#0B5E6B;position:relative;overflow:hidden"><div style="position:absolute;top:16px;left:0;right:0;height:22px;background:#102B3F"></div><div class="t" style="position:absolute;bottom:12px;left:12px;right:12px;background:#FFF7EF;color:#102B3F;border-radius:8px;padding:4px 8px;font-size:13px;border:3px solid #FF7A66">Central: número no verso</div></div><div class="t" style="font-size:17px">Ligue você, de outro telefone.</div></div>
 <div class="card" id="pixok"><div class="t" style="font-size:17px">Pix, só depois <span style="color:#FF7A66">de confirmar.</span></div></div></div>
<div class="lbl" id="lbl">{LBL_T}</div>"""
js2 = """function setTime(t){
  const g = base(t, 'Banco pedindo código?<br><span class="c">Pode ser golpe.</span>');
  if(!g && t>=T.s2 && t<T.conhece){
    if(t<T.s3) caption('Número <span class="c">parece do banco</span>');
    else if(t<T.s4) caption('1. Susto <span class="c">e pressa</span>');
    else if(t<T.s5) caption('2. Pedem <span class="c">senha ou código</span>');
    else if(t<T.s6) caption('3. Conta segura? <span class="c">Golpe</span>');
    else caption('Desligue e <span class="c">ligue você</span>');
  }
  $('hook').style.opacity = t<T.s2 ? Math.min(1,(T.s2-t)/0.35) : 0;
  $('falso').style.opacity = t<1.0 ? 0 : Math.min(1,(t-1.0)/0.25);
  $('falso').style.transform = 'rotate(-14deg) scale('+(t<1.0?1.6:Math.max(1,1.6-(t-1.0)*2.4))+')';
  $('c2').style.opacity = fade(t, T.s2, T.s3); $('pf').style.opacity = inn(t, T.numero);
  $('c3').style.opacity = fade(t, T.s3, T.s4);
  $('c4').style.opacity = fade(t, T.s4, T.s5);
  $('c5').style.opacity = fade(t, T.s5, T.s6); $('np').style.opacity = inn(t, T.naopede)*0.75;
  $('c6').style.opacity = fade(t, T.s6, T.conhece); $('verso').style.opacity = inn(t, T.ligue); $('pixok').style.opacity = inn(t, T.pix);
  $('lbl').style.opacity = (t>=T.s2 && t<T.s3) ? 0.6 : 0;
}"""
build("r2.html", T, body2, js2)
json.dump({"dur":T["total"],"chamada":[0.1,T["s2"]+0.2],"taps":[1.0],"tipos":[],"envio":[],"resposta":[],"cenas":[T["laco"],T["s2"],T["s3"],T["s4"],T["s5"],T["s6"],T["conhece"]],"final":T["fim"]},open("ev_r2.json","w"))

# ---------- Reel 3: sobras ----------
T = TT["s6_reel3_sobras"]
M1="Sobrou arroz, frango e farofa. O que eu faço com isso?"
M2="Receita simples, sem forno, para duas pessoas."
R1="<b>Três ideias</b><br>1. Arroz de forno com frango.<br>2. Bolinho de arroz.<br>3. Frango desfiado com farofa na panela."
R2="<b>Simples, sem forno, para dois</b><br>1. Arroz refogado com frango desfiado.<br>2. Bolinho de arroz na frigideira.<br>3. Frango com farofa, na panela."
POTE = lambda cor, txt, h: f'<div style="width:84px;height:{h}px;background:#fff;border-radius:10px 10px 18px 18px;border-top:10px solid {cor};display:flex;align-items:center;justify-content:center;box-shadow:0 2px 0 rgba(16,43,63,.08)" class="t"><span style="font-size:14px">{txt}</span></div>'
body3 = f"""<div id="hook"><div style="display:flex;flex-direction:column;align-items:center;gap:14px"><div style="display:flex;gap:10px;align-items:flex-end">{POTE('#FF7A66','arroz',62)}{POTE('#0B5E6B','frango',74)}{POTE('#F2C14E','farofa',56)}</div><div class="card" style="flex-direction:row;justify-content:center;gap:8px;width:auto;padding:10px 16px">{STAR}<span class="t" style="font-size:18px">3 receitas com isso</span></div></div></div>
{chatbox('<div class="me" id="m1" style="display:none"></div><div class="ia" id="r1" style="display:none">'+R1+'</div><div class="me" id="m2" style="display:none"></div><div class="ia" id="r2" style="display:none">'+R2+'</div>')}
<div class="lbl" id="lbl">{LBL_C}</div>
<div class="cena" id="c6"><div class="card" style="padding:18px"><svg width="90" height="70" viewBox="0 0 60 46"><path d="M8 18h44v10a14 14 0 0 1-14 14H22A14 14 0 0 1 8 28z" fill="#0B5E6B"/><rect x="2" y="18" width="8" height="5" rx="2" fill="#0B5E6B"/><rect x="50" y="18" width="8" height="5" rx="2" fill="#0B5E6B"/><path d="M22 12c0-4 4-4 4-8M32 12c0-4 4-4 4-8" stroke="#FF7A66" stroke-width="3" stroke-linecap="round" fill="none"/></svg><div class="t" style="font-size:15px;color:#0B5E6B">A escolhida</div><div class="t big" style="font-size:22px">Bolinho de arroz</div></div>
 <div class="card" id="temp"><div class="t big">A ideia é dela.<br><span style="color:#FF7A66">O tempero é seu.</span></div></div></div>"""
js3 = f"""const M1={json.dumps(M1)}, M2={json.dumps(M2)};
function setTime(t){{
  const g = base(t, 'Sobrou comida da ceia?<br><span class="c">Vira receita.</span>');
  if(!g && t>=T.s2 && t<T.conhece){{
    if(t<T.s3) caption('Abra a conversa <span class="c">com a IA</span>');
    else if(t<T.s4) caption('Diga <span class="c">o que sobrou</span>');
    else if(t<T.s5) caption('As ideias <span class="c">aparecem</span>');
    else if(t<T.s6) caption('Peça <span class="c">do seu jeito</span>');
    else caption('O tempero <span class="c">é seu</span>');
  }}
  $('hook').style.opacity = t<T.s2 ? Math.min(1,(T.s2-t)/0.35) : 0;
  $('chat').style.opacity = fade(t, T.s2, T.s6);
  let box='';
  if(t>=T.assim && t<T.assim+4.4) box=typed(t,T.assim,T.assim+4.2,M1);
  else if(t>=T.ajuste && t<T.ajuste+3.2) box=typed(t,T.ajuste,T.ajuste+3.0,M2);
  $('box').textContent=box;
  $('m1').textContent=M1; $('m2').textContent=M2;
  show('m1', t>=T.assim+4.4 && t<T.ajuste+3.2); show('r1', t>=T.s4 && t<T.ajuste+3.2);
  show('m2', t>=T.ajuste+3.2); show('r2', t>=T.refaz);
  tap(t, T.assim+4.3, 289, 500); if(t>=T.ajuste+3.1 && t<T.ajuste+3.8) tap(t, T.ajuste+3.1, 289, 500);
  $('lbl').style.opacity = (t>=T.s2 && t<T.s6) ? 0.6 : 0;
  $('c6').style.opacity = fade(t, T.s6, T.conhece); $('temp').style.opacity = inn(t, T.s6+3.2);
}}"""
build("r3.html", T, body3, js3)
json.dump({"dur":T["total"],"chamada":[],"taps":[T["assim"]+4.3,T["ajuste"]+3.1],"tipos":[[T["assim"],T["assim"]+4.2,40],[T["ajuste"],T["ajuste"]+3.0,30]],"envio":[T["assim"]+4.4,T["ajuste"]+3.2],"resposta":[0.2,T["s4"],T["refaz"]],"cenas":[T["laco"],T["s2"],T["s6"],T["conhece"]],"final":T["fim"]},open("ev_r3.json","w"))
print("ok")
