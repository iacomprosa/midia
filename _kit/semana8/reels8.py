exec(open("base.py").read())
from capas8 import PLANTA, LIVRO, DINO
TT=json.load(open("tempos.json"))
LBL_C="Conversa ilustrativa, não é print real."; LBL_T="Tela ilustrativa."
CAM='<svg id="cam" width="24" height="24" viewBox="0 0 48 48" style="flex:none"><rect x="4" y="13" width="40" height="28" rx="6" fill="#0B5E6B"/><path d="M15 14l4-7h10l4 7z" fill="#0B5E6B"/><circle cx="24" cy="27" r="8" fill="#fff"/></svg>'
def chatbox(inner,cam=""): return f'<div id="chat"><div class="hd"><i></i>Meta AI</div><div id="msgs">{inner}</div><div id="inp"><div class="box" id="box"></div>{cam}<div class="send">{SEND}</div></div></div>'
SELO=lambda i,s,pos,size=34: f'<div class="t" id="{i}" style="position:absolute;{pos};font-size:{size}px;color:#FF7A66;border:5px solid #FF7A66;border-radius:10px;padding:0 10px;transform:rotate(-12deg);background:rgba(255,247,239,.96);opacity:0">{s}</div>'

# ---------- Reel 1: foto ----------
T=TT["s8_reel1_foto"]; T["pega"]=T["tire"]+1.1; T["envie"]=T["s5"]-0.45
M="Que planta é essa, e como eu cuido dela?"
R="Parece um <b>fícus</b>.<br>• Luz: clara, sem sol forte.<br>• Água: quando a terra secar.<br>• Vaso: com furo embaixo."
MENU=lambda tit,it: f'<div style="width:138px;background:#fff;border-radius:14px;padding:12px 10px;box-shadow:0 2px 0 rgba(16,43,63,.1);text-align:center"><div class="t" style="font-size:17px;color:#0B5E6B;margin-bottom:5px">{tit}</div>'+"".join(f'<div style="font-size:14.5px;font-weight:700;line-height:1.7">{x}</div>' for x in it)+'</div>'
body1=f"""<div id="hook"><div style="position:relative;margin-top:30px"><div style="background:#fff;border-radius:18px;padding:12px;box-shadow:0 2px 0 rgba(16,43,63,.1);transform:rotate(-3deg)">{PLANTA(200)}</div>
<div class="t" id="q" style="position:absolute;right:-42px;top:-14px;width:78px;height:78px;border-radius:50% 50% 50% 10px;background:#FF7A66;color:#fff;font-size:52px;display:flex;align-items:center;justify-content:center">?</div></div></div>
{chatbox('<div class="me" id="m1" style="display:none;padding:6px"><div>'+PLANTA(64)+'</div><div id="leg" style="padding:3px 4px 1px;max-width:170px"></div></div><div class="ia" id="r1" style="display:none">'+R+'</div>',CAM)}
<div id="prev" style="position:absolute;left:28px;right:28px;top:205px;height:272px;background:#102B3F;border-radius:22px 22px 0 0;display:flex;align-items:center;justify-content:center;opacity:0">{PLANTA(190)}</div>
<div class="cena" id="c6"><div style="display:flex;align-items:center;gap:8px">{MENU("Menu",["Soup","Fish and rice","Apple pie"])}<svg id="seta" width="26" height="26" viewBox="0 0 48 48" fill="none" stroke="#FF7A66" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><path d="M8 24h30M27 12l12 12-12 12"/></svg><div id="trad" style="opacity:0">{MENU("Cardápio",["Sopa","Peixe com arroz","Torta de maçã"])}</div></div>
<div class="me" id="ped" style="align-self:center;font-size:16px;padding:9px 14px">Traduza para o português.</div>
<div class="card" id="doc" style="flex-direction:row;justify-content:center;gap:12px"><svg width="34" height="34" viewBox="0 0 48 48" fill="none" stroke="#FF7A66" stroke-width="6" stroke-linecap="round"><circle cx="24" cy="24" r="19"/><path d="M11 37L37 11"/></svg><div class="t" style="font-size:18px;text-align:left;line-height:1.15">Não mande foto<br>de documento.</div></div></div>
<div class="lbl" id="lbl">{LBL_C}</div>"""
js1=f"""const M={json.dumps(M)};
function setTime(t){{
  const g=base(t,'Que planta<br>é essa?<br><span class="c">Mande a foto.</span>');
  if(!g && t>=T.s2 && t<T.conhece){{
    if(t<T.s3) caption('Abra <span class="c">a conversa</span>');
    else if(t<T.s4) caption('Tire <span class="c">a foto</span>');
    else if(t<T.s5) caption('Escreva <span class="c">a pergunta</span>');
    else if(t<T.confira) caption('A resposta <span class="c">aparece</span>');
    else if(t<T.s6) caption('Confira <span class="c">a resposta</span>');
    else caption('Outro uso: <span class="c">traduzir</span>');
  }}
  $('hook').style.opacity = t<T.s2 ? Math.min(1,(T.s2-t)/0.35) : 0;
  $('chat').style.opacity=fade(t,T.s2,T.s6);
  $('prev').style.opacity=fade(t,T.pega,T.envie+0.15,0.25);
  $('box').textContent = (t>=T.que && t<T.envie+0.1) ? typed(t,T.que,T.envie-0.35,M) : '';
  $('cam').style.opacity = t<T.pega ? 1 : 0.999;
  $('leg').textContent=M;
  show('m1',t>=T.envie+0.1); show('r1',t>=T.s5+1.0);
  if(t<T.s4) tap(t,T.s3+0.5,274,497); else tap(t,T.envie,310,497);
  $('c6').style.opacity=fade(t,T.s6,T.conhece); $('ped').style.opacity=inn(t,T.mande); $('trad').style.opacity=$('seta').style.opacity=inn(t,T.traduza+0.6); $('doc').style.opacity=inn(t,T.doc);
  $('lbl').style.opacity=(t>=T.s2&&t<T.conhece)?0.6:0;
}}"""
build("r1.html",T,body1,js1)
json.dump({"dur":T["total"],"chamada":[],"taps":[T["s3"]+.5,T["envie"]],"tipos":[[T["que"],T["envie"]-.35,40]],"envio":[T["envie"]+.1],"resposta":[0.2,T["s5"]+1.0,T["traduza"]+.6],"cenas":[T["laco"],T["s2"],T["s6"],T["conhece"]],"final":T["fim"]},open("ev_r1.json","w"))

# ---------- Reel 2: prova de vida ----------
T=TT["s8_reel2_prova-de-vida"]
PHONE=lambda inner,w=200,h=280: f'<div style="width:{w}px;height:{h}px;background:#102B3F;border-radius:26px;border:6px solid #fff;box-shadow:0 2px 0 rgba(16,43,63,.1);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;position:relative">{inner}</div>'
AL=lambda s:f'<svg width="{s}" height="{s}" viewBox="0 0 48 48" style="flex:none"><path d="M24 5l20 36H4z" fill="#FF7A66" stroke="#FF7A66" stroke-width="4" stroke-linejoin="round"/><path d="M24 17v12" stroke="#fff" stroke-width="4.5" stroke-linecap="round"/><circle cx="24" cy="35.5" r="2.7" fill="#fff"/></svg>'
IC=lambda p:f'<svg width="38" height="38" viewBox="0 0 48 48" fill="none" stroke="#0B5E6B" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" style="flex:none">{p}</svg>'
CAD=IC('<rect x="9" y="21" width="30" height="21" rx="5"/><path d="M15 21v-6a9 9 0 0 1 18 0v6"/>'); IDT=IC('<rect x="4" y="10" width="40" height="28" rx="5"/><circle cx="16" cy="21" r="4"/><path d="M10 31c2-4 10-4 12 0M28 20h10M28 28h10"/>'); CARTAO=IC('<rect x="4" y="10" width="40" height="28" rx="5"/><path d="M4 19h40M11 30h9"/>'); CASA=IC('<path d="M5 23L24 7l19 16M11 20v21h26V20M20 41V29h8v12"/>'); FONE=IC('<path d="M14 6l7 9-4 6c2 5 5 8 10 10l6-4 9 7c-1 6-5 8-9 8C19 41 7 29 6 15c0-4 2-8 8-9z"/>')
ROW=lambda ic,tx,i="",ex="":f'<div class="card" {f"id={i}" if i else ""} style="flex-direction:row;justify-content:flex-start;gap:14px;padding:11px 18px;text-align:left">{ic}<div class="t big">{tx}</div>{ex}</div>'
NO='<svg width="38" height="38" viewBox="0 0 48 48" fill="none" stroke="#FF7A66" stroke-width="6" stroke-linecap="round" style="flex:none"><circle cx="24" cy="24" r="19"/><path d="M11 37L37 11"/></svg>'
body2=f"""<div id="hook" style="padding-top:8px">{PHONE(AL(66)+'<div style="background:#FFF7EF;color:#102B3F;font-size:16px;font-weight:700;padding:8px 11px;border-radius:14px 14px 14px 4px;line-height:1.3;margin-bottom:34px">Benefício bloqueado!<br><span style="color:#0B5E6B;text-decoration:underline">Faça a prova de vida</span></div>'+SELO('falso','GOLPE','top:206px;left:-26px',36))}</div>
<div class="cena" id="c2"><div class="card" style="align-items:flex-start;text-align:left;gap:10px;padding:16px 18px"><div style="display:flex;align-items:center;gap:10px"><div style="width:36px;height:36px;border-radius:50%;background:#C9D3D8"></div><div style="font-size:15px;font-weight:700">Número desconhecido</div></div><div style="background:#F4F0EB;border-radius:4px 16px 16px 16px;padding:11px 14px;font-size:17px;font-weight:700;line-height:1.35">Aqui é do INSS. Falta a sua prova de vida.</div><div id="ame" style="background:#F4F0EB;border-radius:4px 16px 16px 16px;padding:11px 14px;font-size:17px;font-weight:700;line-height:1.35;color:#C4452F">Seu benefício vai ser bloqueado hoje!</div></div><div class="t" id="pf" style="background:#FF7A66;color:#fff;font-size:18px;border-radius:10px;padding:5px 14px">Mensagem falsa</div></div>
<div class="cena" id="c3"><div class="num t">1</div><div class="card"><div style="background:#F4F0EB;border-radius:14px 14px 14px 4px;padding:9px 14px;font-size:16px;font-weight:700">Regularize: <span style="color:#0B5E6B;text-decoration:underline">toque no link</span></div></div><div class="card" id="nm"><div class="t big">O INSS não manda link<br><span style="color:#FF7A66">para a prova de vida.</span></div></div></div>
<div class="cena" id="c4"><div class="num t">2</div>{ROW(CAD,"Senha")}{ROW(IDT,"Documento","dd")}{ROW(CARTAO,"Dados do banco","db")}</div>
<div class="cena" id="c5"><div class="num t">3</div>{ROW(CARTAO,"Pede pagamento")}{ROW(CASA,"ou vai até<br>a sua casa","dc")}</div>
<div class="cena" id="c6">{ROW(NO,"Não toque. Não pague.")}{ROW('<div class="t" style="width:42px;height:42px;border-radius:11px;background:#0B5E6B;color:#fff;font-size:13px;display:flex;align-items:center;justify-content:center;flex:none">INSS</div>','Abra você o<br>aplicativo Meu INSS',"da")}{ROW(FONE,'ou ligue <span style="color:#FF7A66;font-size:32px">135</span>',"dl")}</div>
<div class="lbl" id="lbl">{LBL_T}</div>"""
js2="""function setTime(t){
  const g=base(t,'Prova de vida por link?<br><span class="c">Pode ser golpe.</span>');
  if(!g && t>=T.s2 && t<T.conhece){
    if(t<T.s3) caption('Ameaçam bloquear<br><span class="c">o benefício</span>');
    else if(t<T.s4) caption('1. Vem <span class="c">um link</span>');
    else if(t<T.s5) caption('2. Pede <span class="c">seus dados</span>');
    else if(t<T.s6) caption('3. Pagamento <span class="c">ou visita</span>');
    else caption('Confira <span class="c">no lugar certo</span>');
  }
  $('hook').style.opacity=t<T.s2?Math.min(1,(T.s2-t)/0.35):0;
  const s=1.6; $('falso').style.opacity=t<s?0:Math.min(1,(t-s)/0.25);
  $('falso').style.transform='rotate(-14deg) scale('+(t<s?1.6:Math.max(1,1.6-(t-s)*2.4))+')';
  $('c2').style.opacity=fade(t,T.s2,T.s3); $('ame').style.opacity=inn(t,T.bloq); $('pf').style.opacity=inn(t,T.bloq+1.2);
  $('c3').style.opacity=fade(t,T.s3,T.s4); $('nm').style.opacity=inn(t,T.naomanda);
  $('c4').style.opacity=fade(t,T.s4,T.s5); $('dd').style.opacity=inn(t,T.docu); $('db').style.opacity=inn(t,T.banco);
  $('c5').style.opacity=fade(t,T.s5,T.s6); $('dc').style.opacity=inn(t,T.casa);
  $('c6').style.opacity=fade(t,T.s6,T.conhece); $('da').style.opacity=inn(t,T.app); $('dl').style.opacity=inn(t,T.ligue);
  $('lbl').style.opacity=(t>=T.s2&&t<T.s6)?0.6:0;
}"""
build("r2.html",T,body2,js2)
json.dump({"dur":T["total"],"chamada":[],"taps":[1.6],"tipos":[],"envio":[],"resposta":[0.2,T["app"],T["ligue"]],"cenas":[T["laco"],T["s2"],T["s3"],T["s4"],T["s5"],T["s6"],T["conhece"]],"final":T["fim"]},open("ev_r2.json","w"))

# ---------- Reel 3: história ----------
T=TT["s8_reel3_historia"]; T["env1"]=T["nome"]-0.1; T["env2"]=T["ela"]-0.2
M1="Conte uma história curta para uma criança de 5 anos que gosta de dinossauro."; M2="Termine com todo mundo dormindo."
R1="<b>O dinossauro que tinha medo do escuro</b><br>Era uma vez o Dino, verde e comilão. De noite, ele pedia: “Lua, fica aqui?”. E a lua ficava. Um dia, os vaga-lumes vieram brincar..."
R2="<b>Novo final</b><br>Os vaga-lumes bocejaram. A lua bocejou. O Dino fechou os olhos, bem devagar. E todo mundo dormiu. Fim."
body3=f"""<div id="hook"><div style="margin-top:46px" id="liv">{LIVRO}</div></div>
{chatbox('<div class="me" id="m1" style="display:none"></div><div class="ia" id="r1" style="display:none">'+R1+'</div><div class="me" id="m2" style="display:none"></div><div class="ia" id="r2" style="display:none">'+R2+'</div>')}
<div class="lbl" id="lbl">{LBL_C}</div>
<div id="nn" class="t" style="position:absolute;left:0;right:0;top:272px;display:flex;justify-content:center;opacity:0"><span style="background:#FF7A66;color:#fff;font-size:18px;border-radius:10px;padding:6px 14px">Sem o nome da criança</span></div>
<div class="cena" id="c6">{LIVRO}<div class="card" id="vz" style="margin-top:8px"><div class="t big">A história é dela.<br><span style="color:#FF7A66">A voz é sua.</span></div></div></div>"""
js3=f"""const M1={json.dumps(M1)},M2={json.dumps(M2)};
function setTime(t){{
  const g=base(t,'História para<br>o neto?<br><span class="c">A IA inventa.</span>');
  if(!g && t>=T.s2 && t<T.conhece){{
    if(t<T.s3) caption('Abra <span class="c">a conversa</span>');
    else if(t<T.s4) caption('Diga <span class="c">do que gosta</span>');
    else if(t<T.leia) caption('A história <span class="c">aparece</span>');
    else if(t<T.s5) caption('Leia <span class="c">antes</span>');
    else if(t<T.s6) caption('Mude <span class="c">o final</span>');
    else caption('A voz <span class="c">é sua</span>');
  }}
  $('hook').style.opacity=t<T.s2?Math.min(1,(T.s2-t)/0.35):0;
  $('chat').style.opacity=fade(t,T.s2,T.s6);
  let box='';
  if(t>=T.conte&&t<T.env1+0.1) box=typed(t,T.conte,T.env1-0.3,M1);
  else if(t>=T.termine&&t<T.env2+0.1) box=typed(t,T.termine,T.env2-0.3,M2);
  $('box').textContent=box; $('m1').textContent=M1; $('m2').textContent=M2;
  show('m1',t>=T.env1+0.1&&t<T.env2+0.1); show('r1',t>=T.s4+0.6&&t<T.env2+0.1);
  show('m2',t>=T.env2+0.1); show('r2',t>=T.ela+0.5);
  $('nn').style.opacity=fade(t,T.nome+0.3,T.s4+0.3);
  if(t<T.s5) tap(t,T.env1,310,497); else tap(t,T.env2,310,497);
  $('lbl').style.opacity=(t>=T.s2&&t<T.s6)?0.6:0;
  $('c6').style.opacity=fade(t,T.s6,T.conhece); $('vz').style.opacity=inn(t,T.s6+0.2);
}}"""
build("r3.html",T,body3,js3)
json.dump({"dur":T["total"],"chamada":[],"taps":[T["env1"],T["env2"]],"tipos":[[T["conte"],T["env1"]-.3,60],[T["termine"],T["env2"]-.3,32]],"envio":[T["env1"]+.1,T["env2"]+.1],"resposta":[0.2,T["s4"]+.6,T["ela"]+.5],"cenas":[T["laco"],T["s2"],T["s6"],T["conhece"]],"final":T["fim"]},open("ev_r3.json","w"))
