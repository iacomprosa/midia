exec(open("base.py").read())
TT = json.load(open("tempos.json"))
LBL_C = "Conversa ilustrativa, não é print real."
def chatbox(inner): return f'<div id="chat"><div class="hd"><i></i>Meta AI</div><div id="msgs">{inner}</div><div id="inp"><div class="box" id="box"></div><div class="send">{SEND}</div></div></div>'
# ---------- Reel 1: mais simples ----------
T = TT["s5_reel1_mais-simples"]
Q1="O que é nuvem no celular?"; M2="Explique de um jeito mais simples"; M3="Me dê um exemplo"
R1="<b>Nuvem</b> é o armazenamento remoto de dados em servidores, com sincronização automática entre dispositivos e backup incremental..."
R2="Claro! Nuvem é um lugar fora do seu celular, na internet, onde suas fotos e arquivos ficam guardados."
R3="Por exemplo: você tira uma foto. Ela fica guardada na nuvem. Se trocar de celular, a foto continua lá."
body1 = f"""<div id="hook"><div class="card" style="align-items:flex-start;text-align:left;padding:16px 18px;gap:10px"><div class="t" style="font-size:15px;color:#0B5E6B">Resposta da IA</div><div style="font-size:17px;font-weight:700;line-height:1.45;opacity:.6"><s>armazenamento remoto</s><br><s>servidores sincronizados</s><br><s>backup incremental</s></div><div class="t" style="font-size:22px;color:#FF7A66">???</div></div></div>
{chatbox('<div class="me" id="m1" style="display:none"></div><div class="ia" id="r1" style="display:none">'+R1+'</div><div class="me" id="m2" style="display:none"></div><div class="ia" id="r2" style="display:none">'+R2+'</div><div class="me" id="m3" style="display:none"></div><div class="ia" id="r3" style="display:none">'+R3+'</div>')}
<div class="lbl" id="lbl">{LBL_C}</div>"""
js1 = f"""const Q1={json.dumps(Q1)}, M2={json.dumps(M2)}, M3={json.dumps(M3)};
function setTime(t){{
  const g = base(t, 'Resposta difícil?<br><span class="c">Tem solução.</span>');
  if(!g && t>=T.s2 && t<T.conhece){{
    if(t<T.s3) caption('Abra a conversa <span class="c">com a IA</span>');
    else if(t<T.s4) caption('Pergunte <span class="c">do seu jeito</span>');
    else if(t<T.s5) caption('Peça: <span class="c">mais simples</span>');
    else if(t<T.s6) caption('Agora deu <span class="c">para entender</span>');
    else caption('Peça <span class="c">um exemplo</span>');
  }}
  $('hook').style.opacity = t<T.s2 ? Math.min(1,(T.s2-t)/0.35) : 0;
  $('chat').style.opacity = fade(t, T.s2, T.conhece);
  const a1=T.assim, a2=T.escreva, a3=T.exemplo;
  let box='';
  if(t>=a1 && t<a1+2.3) box=typed(t,a1,a1+2.1,Q1);
  else if(t>=a2 && t<T.toque) box=typed(t,a2,T.toque-0.3,M2);
  else if(t>=a3 && t<a3+1.6) box=typed(t,a3,a3+1.4,M3);
  $('box').textContent=box;
  $('m1').textContent=Q1; $('m2').textContent=M2; $('m3').textContent=M3;
  show('m1', t>=a1+2.3 && t<T.toque); show('r1', t>=T.s4r && t<T.toque);
  show('m2', t>=T.toque && t<a3+1.6); show('r2', t>=T.s5);
  show('m3', t>=a3+1.6); show('r3', t>=a3+2.6);
  tap(t, a1+2.2, 289, 500); if(t>=T.toque-0.1 && t<T.toque+0.6) tap(t, T.toque-0.1, 289, 500); if(t>=a3+1.5 && t<a3+2.2) tap(t, a3+1.5, 289, 500);
  $('lbl').style.opacity = (t>=T.s2 && t<T.conhece) ? 0.6 : 0;
}}"""
build("r1.html", T, body1, js1)
ev1={"dur":T["total"],"chamada":[],"taps":[T["assim"]+2.2,T["toque"]-0.1,T["exemplo"]+1.5],"tipos":[[T["assim"],T["assim"]+2.1,27],[T["escreva"],T["toque"]-0.3,33],[T["exemplo"],T["exemplo"]+1.4,16]],"envio":[T["assim"]+2.3,T["toque"],T["exemplo"]+1.6],"resposta":[0.2,T["s4r"],T["s5"],T["exemplo"]+2.6],"cenas":[T["laco"],T["s2"],T["conhece"]],"final":T["fim"]}
json.dump(ev1,open("ev_r1.json","w"))

# ---------- Reel 2: amor falso ----------
T = TT["s5_reel2_amor-falso"]
PERSON = '<svg width="{s}" height="{s}" viewBox="0 0 48 48"><circle cx="24" cy="17" r="9" fill="#5E7A8C"/><path d="M8 44c2-10 8-15 16-15s14 5 16 15z" fill="#5E7A8C"/></svg>'
HEART = '<svg width="{s}" height="{s}" viewBox="0 0 48 48"><path d="M24 39S8 29 8 18a8 8 0 0 1 16-3 8 8 0 0 1 16 3c0 11-16 21-16 21z" fill="#FF7A66"/></svg>'
PHONE = lambda inner, w=170, h=250: f'<div style="width:{w}px;height:{h}px;background:#102B3F;border-radius:26px;border:6px solid #fff;box-shadow:0 2px 0 rgba(16,43,63,.1);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;position:relative">{inner}</div>'
BUB = lambda s: f'<div style="background:#FFF7EF;color:#102B3F;font-size:15px;font-weight:700;padding:7px 11px;border-radius:14px 14px 14px 4px;line-height:1.25">{s}</div>'
body2 = f"""<div id="hook">{PHONE(HEART.format(s=70)+BUB('Me empresta<br>R$ 500?')+'<div class="t" id="falso" style="position:absolute;top:205px;left:-26px;font-size:36px;color:#FF7A66;border:5px solid #FF7A66;border-radius:10px;padding:0 10px;transform:rotate(-14deg);background:rgba(255,247,239,.94);opacity:0">GOLPE</div>', 190, 280)}</div>
<div class="cena" id="c2"><div class="card"><div style="position:relative">{PERSON.format(s=96)}<span style="position:absolute;left:50%;bottom:-6px;transform:translateX(-50%);white-space:nowrap;background:rgba(16,43,63,.8);color:#fff;font-size:10px;font-weight:700;border-radius:6px;padding:2px 7px">Foto feita por IA</span></div>
 <div class="t big" style="margin-top:6px">Perfil falso,<br><span style="color:#FF7A66">foto bonita.</span></div>
 <div id="elog" style="display:flex;flex-direction:column;gap:6px;align-items:center">{BUB('Bom dia! Pensei em você.')}{BUB('Um dia vamos nos ver.')}</div></div></div>
<div class="cena" id="c3"><div class="num t">1</div><div class="card"><div>{HEART.format(s=34)*5}</div><div class="t big">Carinho rápido demais</div><div style="font-size:14px;font-weight:700;opacity:.75">de quem você nunca viu ao vivo.</div></div></div>
<div class="cena" id="c4"><div class="num t">2</div><div class="card"><svg width="80" height="70" viewBox="0 0 48 42" fill="none" stroke="#0B5E6B" stroke-width="2.6" stroke-linejoin="round"><path d="M4 12l20-8 20 8v20l-20 8-20-8z"/><path d="M4 12l20 8 20-8M24 20v20"/><rect x="30" y="22" width="14" height="12" rx="2" fill="#FF7A66" stroke="#FF7A66"/><path d="M33 22v-3a4 4 0 0 1 8 0v3" stroke="#FF7A66"/></svg><div class="t big">História triste<br>e urgente</div><div id="taxa" style="font-size:14px;font-weight:700;opacity:.75">"Pague a taxa para liberar."</div></div></div>
<div class="cena" id="c5"><div class="num t">3</div><div class="card"><svg width="70" height="70" viewBox="0 0 48 48" fill="none" stroke="#0B5E6B" stroke-width="3" stroke-linecap="round"><circle cx="24" cy="24" r="18"/><path d="M17 30h14"/><path d="M24 12v26" stroke="#FF7A66" stroke-width="4"/></svg><div class="t big">Pede segredo</div><div style="font-size:14px;font-weight:700;opacity:.75">"Não conte para a família."</div></div></div>
<div class="cena" id="c6"><div class="card"><div class="t" style="font-size:20px;color:#fff;background:#0B5E6B;border-radius:12px;padding:8px 18px;position:relative">Pix<svg style="position:absolute;inset:0;margin:auto" width="100%" height="100%" viewBox="0 0 100 40" preserveAspectRatio="none"><path d="M5 5L95 35M95 5L5 35" stroke="#FF7A66" stroke-width="5"/></svg></div><div class="t big">Não mande Pix.</div><div id="conte" style="font-size:15px;font-weight:700;opacity:.8">Conte para alguém de confiança.</div></div>
 <div class="card" id="guarde"><svg width="44" height="44" viewBox="0 0 48 48" fill="none" stroke="#0B5E6B" stroke-width="3" stroke-linejoin="round"><path d="M8 10h32a4 4 0 0 1 4 4v16a4 4 0 0 1-4 4H20l-8 7v-7H8a4 4 0 0 1-4-4V14a4 4 0 0 1 4-4z"/><path d="M16 22l5 5 10-10" stroke="#FF7A66"/></svg><div class="t" style="font-size:17px">Não apague as mensagens.</div></div></div>
<div class="lbl" id="lbl">Ilustração. Não representa nenhuma pessoa real.</div>"""
js2 = """function setTime(t){
  const g = base(t, 'Amor pediu dinheiro?<br><span class="c">Pode ser golpe.</span>');
  if(!g && t>=T.s2 && t<T.conhece){
    if(t<T.s3) caption('Perfil falso, <span class="c">foto de IA</span>');
    else if(t<T.s4) caption('1. Carinho <span class="c">rápido demais</span>');
    else if(t<T.s5) caption('2. História <span class="c">triste e urgente</span>');
    else if(t<T.s6) caption('3. Pede <span class="c">segredo</span>');
    else if(t<T.s7) caption('Não mande <span class="c">Pix</span>');
    else caption('Guarde <span class="c">as mensagens</span>');
  }
  $('hook').style.opacity = t<T.s2 ? Math.min(1,(T.s2-t)/0.35) : 0;
  $('falso').style.opacity = t<0.35 ? 0 : Math.min(1,(t-0.35)/0.25);
  $('falso').style.transform = 'rotate(-14deg) scale('+(t<0.35?1.6:Math.max(1,1.6-(t-0.35)*2.4))+')';
  $('c2').style.opacity = fade(t, T.s2, T.s3); $('elog').style.opacity = inn(t, T.elogio);
  $('c3').style.opacity = fade(t, T.s3, T.s4);
  $('c4').style.opacity = fade(t, T.s4, T.s5); $('taxa').style.opacity = inn(t, T.taxa)*0.75;
  $('c5').style.opacity = fade(t, T.s5, T.s6);
  $('c6').style.opacity = fade(t, T.s6, T.conhece); $('conte').style.opacity = inn(t, T.conte)*0.8; $('guarde').style.opacity = inn(t, T.s7);
  $('lbl').style.opacity = t<T.s3 ? 0.6 : 0;
}"""
build("r2.html", T, body2, js2)
json.dump({"dur":T["total"],"chamada":[],"taps":[0.35],"tipos":[],"envio":[],"resposta":[],"cenas":[T["laco"],T["s2"],T["s3"],T["s4"],T["s5"],T["s6"],T["conhece"]],"final":T["fim"]},open("ev_r2.json","w"))

# ---------- Reel 3: brincadeiras ----------
T = TT["s5_reel3_brincadeiras"]
M1="Me dê três ideias de brincadeira para o Natal, com crianças e avós juntos."
M2="Sem precisar comprar nada, e que dê para jogar sentado."
R1="<b>Três ideias</b><br>1. Mímica de filmes: um imita, os outros adivinham.<br>2. Adivinhe o som: imitar bichos e objetos.<br>3. Quem sou eu?: um nome na testa, perguntas de sim ou não."
R2="<b>Sem comprar nada, sentados</b><br>1. Quem sou eu?, com papel e caneta.<br>2. Adivinhe o som.<br>3. Telefone sem fio."
STAR='<svg width="22" height="22" viewBox="0 0 24 24"><path d="M12 2l2.6 6.9L22 9.3l-5.8 4.6L18.2 21 12 17l-6.2 4 2-7.1L2 9.3l7.4-.4z" fill="#FF7A66"/></svg>'
body3 = f"""<div id="hook"><div class="card" style="align-items:flex-start;text-align:left;padding:16px 18px"><div class="t" style="font-size:16px;color:#0B5E6B;display:flex;gap:6px;align-items:center">{STAR} Ideias da IA</div><div style="font-size:19px;font-weight:700;line-height:1.55">1. Mímica de filmes<br>2. Adivinhe o som<br>3. <span style="color:#FF7A66">Quem sou eu?</span></div></div></div>
{chatbox('<div class="me" id="m1" style="display:none"></div><div class="ia" id="r1" style="display:none">'+R1+'</div><div class="me" id="m2" style="display:none"></div><div class="ia" id="r2" style="display:none">'+R2+'</div>')}
<div class="lbl" id="lbl">{LBL_C}</div>
<div class="cena" id="c6"><div class="card" style="padding:18px"><div class="t" style="font-size:15px;color:#0B5E6B">A escolhida</div><div class="t big" style="font-size:24px">Quem sou eu?</div><div style="font-size:14px;font-weight:700;opacity:.75">Papel, caneta e a família toda.</div></div></div>
<div class="cena" id="c7"><div class="card"><svg width="64" height="64" viewBox="0 0 48 48" fill="none" stroke="#FF7A66" stroke-width="3" stroke-linejoin="round"><path d="M24 39S8 29 8 18a8 8 0 0 1 16-3 8 8 0 0 1 16 3c0 11-16 21-16 21z"/></svg><div class="t big">A ideia é dela.<br><span style="color:#FF7A66">A risada é de vocês.</span></div></div></div>"""
js3 = f"""const M1={json.dumps(M1)}, M2={json.dumps(M2)};
function setTime(t){{
  const g = base(t, 'Brincadeira no Natal?<br><span class="c">A IA dá ideias.</span>');
  if(!g && t>=T.s2 && t<T.conhece){{
    if(t<T.s3) caption('Abra a conversa <span class="c">com a IA</span>');
    else if(t<T.s4) caption('Diga quem <span class="c">vai estar lá</span>');
    else if(t<T.s5) caption('As ideias <span class="c">aparecem</span>');
    else if(t<T.s6) caption('Peça <span class="c">o ajuste</span>');
    else if(t<T.s7) caption('Chame <span class="c">todo mundo</span>');
    else caption('A risada <span class="c">é de vocês</span>');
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
  $('c6').style.opacity = fade(t, T.s6, T.s7);
  $('c7').style.opacity = fade(t, T.s7, T.conhece);
}}"""
build("r3.html", T, body3, js3)
json.dump({"dur":T["total"],"chamada":[],"taps":[T["assim"]+4.3,T["ajuste"]+3.1],"tipos":[[T["assim"],T["assim"]+4.2,40],[T["ajuste"],T["ajuste"]+3.0,25]],"envio":[T["assim"]+4.4,T["ajuste"]+3.2],"resposta":[0.2,T["s4"],T["refaz"]],"cenas":[T["laco"],T["s2"],T["s6"],T["s7"],T["conhece"]],"final":T["fim"]},open("ev_r3.json","w"))
print("ok")
