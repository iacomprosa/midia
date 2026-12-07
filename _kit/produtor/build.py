"""Produtor IA com Prosa — monta carrosséis 4:5 em HTML seguindo o manual v1.1.
Uso: python3 build.py <spec.json> <saida.html>
"""
import base64, json, sys
from pathlib import Path

ROOT = Path(__file__).parent
FONTS = ROOT.parent / "fonts"
LOGO = ROOT.parent / "marca"

# --- manual v1.1
PETROL, CORAL, CREAM, NAVY, WHITE = "#0B5E6B", "#FF7A66", "#FFF7EF", "#102B3F", "#FFFFFF"
CARD = "#FBEADF"           # pêssego muito claro (cards)
CARD_LINE = "#F2D9C8"
W, H = 420, 525            # layout; export escala para 1080×1350


def b64(p): return base64.b64encode(Path(p).read_bytes()).decode()


def font_faces():
    out = []
    for w in (800, 900):
        out.append(f"@font-face{{font-family:'Nunito';font-weight:{w};src:url(data:font/woff2;base64,{b64(FONTS/'fontsource-nunito-5.3.0/package/files'/f'nunito-latin-{w}-normal.woff2')}) format('woff2');}}")
    for w in (400, 600, 700):
        out.append(f"@font-face{{font-family:'Nunito Sans';font-weight:{w};src:url(data:font/woff2;base64,{b64(FONTS/'fontsource-nunito-sans-5.3.0/package/files'/f'nunito-sans-latin-{w}-normal.woff2')}) format('woff2');}}")
    return "".join(out)


def symbol(size, dark=True):
    # dark=True: fundo claro -> logo oficial (quadrado petróleo, cantos arredondados)
    # dark=False: fundo escuro -> símbolo oficial transparente
    svg = (LOGO / ("logo_tile.svg" if dark else "simbolo_transparente.svg")).read_text()
    r = "border-radius:22%;" if dark else ""
    return f'<img src="data:image/svg+xml;base64,{base64.b64encode(svg.encode()).decode()}" style="width:{size}px;height:{size}px;display:block;{r}">'


def lockup(dark_bg=False):
    # símbolo + wordmark; wordmark em HTML (manual §4)
    navy = CREAM if dark_bg else NAVY
    petrol = CREAM if dark_bg else PETROL
    return f'''<div style="display:flex;align-items:center;justify-content:center;gap:10px;">
  <div>{symbol(46, not dark_bg)}</div>
  <div><div class="t" style="font-size:23px;line-height:1;letter-spacing:-.4px;"><span style="color:{petrol};">IA</span> <span style="color:{navy};">com</span> <span style="color:{CORAL};">Prosa</span></div>
  <div class="b" style="font-size:11.5px;font-weight:600;color:{navy};margin-top:3px;">IA em conversa simples.</div></div></div>'''


def waves(variant=0, last=False):
    """Ondas orgânicas nos cantos. variant alterna a composição; a onda inferior direita só na última tela (sem botão)."""
    tr = f'<svg class="deco" style="position:absolute;top:0;right:0;" width="132" height="128" viewBox="0 0 132 128"><path d="M34 0h98v104c-18 8-36-4-44-26C82 56 60 50 44 30 38 22 34 10 34 0z" fill="{CORAL}"/><path d="M62 0h70v62c-13 3-27-5-34-19C92 30 72 26 64 14 62 10 62 4 62 0z" fill="{PETROL}"/></svg>'
    bl = f'<svg class="deco" style="position:absolute;bottom:0;left:0;" width="170" height="56" viewBox="0 0 170 56"><path d="M0 12c26-5 50 5 70 22 20 18 48 24 100 20v2H0z" fill="{PETROL}"/></svg>'
    br = f'<svg class="deco" style="position:absolute;bottom:0;right:0;" width="120" height="34" viewBox="0 0 120 34"><path d="M0 34c22-22 60-30 120-24v24z" fill="{CORAL}"/></svg>'
    tl = f'<svg class="deco" style="position:absolute;top:0;left:0;" width="110" height="90" viewBox="0 0 110 90"><path d="M0 0h80c6 20-6 40-28 48C30 56 10 70 0 90z" fill="{PETROL}" opacity=".9"/></svg>'
    if not last:
        br = ''
    sets = [tr + bl + br, tr + bl, tl + br + bl]
    return sets[variant % len(sets)]


def rays(size=30, rot=0):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 40 40" style="transform:rotate({rot}deg);flex:none;" stroke="{CORAL}" stroke-width="5" stroke-linecap="round"><line x1="7" y1="15" x2="16" y2="21"/><line x1="18" y1="4" x2="21" y2="14"/><line x1="4" y1="29" x2="14" y2="29"/></svg>'


ICONS = {
    "chat": '<path d="M8 10h32a6 6 0 0 1 6 6v14a6 6 0 0 1-6 6H22l-9 7v-7H8a6 6 0 0 1-6-6V16a6 6 0 0 1 6-6z"/><circle cx="17" cy="23" r="1.7" fill="C"/><circle cx="24" cy="23" r="1.7" fill="C"/><circle cx="31" cy="23" r="1.7" fill="C"/>',
    "pot": '<path d="M8 22h32v6a12 12 0 0 1-12 12h-8A12 12 0 0 1 8 28z"/><path d="M4 22h40M18 16c0-3 3-3 3-6M27 16c0-3 3-3 3-6"/>',
    "mail": '<rect x="6" y="11" width="36" height="26" rx="4"/><path d="M7 13l17 13 17-13"/>',
    "bag": '<rect x="8" y="16" width="32" height="24" rx="4"/><path d="M18 16v-4a3 3 0 0 1 3-3h6a3 3 0 0 1 3 3v4M8 26h32"/>',
    "book": '<path d="M24 12c-5-3-11-3-17-2v26c6-1 12-1 17 2 5-3 11-3 17-2V10c-6-1-12-1-17 2zM24 12v26"/>',
    "heart": '<path d="M24 39S8 29 8 18a8 8 0 0 1 16-3 8 8 0 0 1 16 3c0 11-16 21-16 21z"/>',
    "repeat": '<path d="M10 20a14 14 0 0 1 25-6l4 4M38 28a14 14 0 0 1-25 6l-4-4M39 10v8h-8M9 38v-8h8"/>',
    "check": '<circle cx="24" cy="24" r="16"/><path d="M16 24l6 6 11-12"/>',
    "alert": '<path d="M24 7l19 33H5z"/><path d="M24 19v10"/><circle cx="24" cy="34" r="1.8" fill="C"/>',
    "shield_lock": '<path d="M24 5l16 6v12c0 10-7 18-16 21C15 41 8 33 8 23V11z"/><rect x="18" y="22" width="12" height="10" rx="2" stroke="A"/><path d="M20 22v-3a4 4 0 0 1 8 0v3" stroke="A"/>',
    "shield_card": '<path d="M24 5l16 6v12c0 10-7 18-16 21C15 41 8 33 8 23V11z"/><rect x="15" y="19" width="18" height="12" rx="2" stroke="A"/><path d="M15 24h18" stroke="A"/>',
    "shield_id": '<path d="M24 5l16 6v12c0 10-7 18-16 21C15 41 8 33 8 23V11z"/><rect x="14" y="18" width="20" height="14" rx="2" stroke="A"/><circle cx="20" cy="24" r="2.2" stroke="A"/><path d="M25 22h6M25 27h6" stroke="A"/>',
    "shield_check": '<path d="M24 5l16 6v12c0 10-7 18-16 21C15 41 8 33 8 23V11z"/><path d="M16 24l6 6 11-12" stroke="A"/>',
    "bookmark": '<path d="M13 7h22v34l-11-8-11 8z"/>',
    "phone": '<rect x="13" y="4" width="22" height="40" rx="5"/><path d="M21 39h6"/>',
    "lamp": '<path d="M17 30a10 10 0 1 1 14 0c-2 2-3 4-3 6h-8c0-2-1-4-3-6z"/><path d="M20 40h8M21 44h6"/>',
}


def icon(name, size=36, color=PETROL, accent=CORAL):
    body = ICONS[name].replace('fill="C"', f'fill="{color}"').replace('stroke="A"', f'stroke="{accent}"')
    return f'<svg width="{size}" height="{size}" viewBox="0 0 48 48" fill="none" stroke="{color}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" style="flex:none;">{body}</svg>'


def card(ic, title, sub=None, number=None):
    lead = (f'<div class="t" style="width:34px;height:34px;border-radius:9px;background:{CORAL};color:#fff;font-size:19px;display:flex;align-items:center;justify-content:center;flex:none;">{number}</div>'
            if number else icon(ic, 40))
    sub_html = f'<div class="b" style="font-size:14px;color:{NAVY};opacity:.8;margin-top:2px;">{sub}</div>' if sub else ""
    return f'''<div style="display:flex;align-items:center;gap:13px;background:{CARD};border-radius:18px;padding:11px 15px;">
  {lead}<div><div class="t" style="font-size:19px;line-height:1.15;color:{NAVY};letter-spacing:-.2px;">{title}</div>{sub_html}</div></div>'''


def prompt_box(number, text, hint=None):
    """Pedido pronto para copiar: número coral + balão grande em petróleo."""
    hint_html = f'<p class="b" style="font-size:16.5px;line-height:1.4;color:{NAVY};margin-top:4px;">{hint}</p>' if hint else ""
    return f'''<div style="display:flex;align-items:center;gap:10px;margin-bottom:10px;">
  <div class="t" style="width:44px;height:44px;border-radius:12px;background:{CORAL};color:#fff;font-size:24px;display:flex;align-items:center;justify-content:center;flex:none;">{number}</div>
  <span class="b" style="font-size:14px;font-weight:700;letter-spacing:1.5px;color:{PETROL};">COPIE ESTE PEDIDO</span></div>
<div style="background:{PETROL};border-radius:22px 22px 22px 6px;padding:18px 20px;">
  <p class="t" style="font-size:24px;line-height:1.22;color:#fff;letter-spacing:-.3px;">“{text}”</p></div>
{hint_html}'''


def heading(text, size=36):
    """Aceita *palavra* para coral."""
    import re
    html = re.sub(r"\*(.+?)\*", f'<span style="color:{CORAL};">\\1</span>', text).replace("\n", "<br>")
    return f'<h2 class="t" style="font-size:{size}px;line-height:1.04;color:{NAVY};">{html}</h2><div style="width:64px;height:5px;border-radius:3px;background:{CORAL};margin:11px 0 14px;"></div>'


def para(text, size=18):
    return f'<p class="b" style="font-size:{size}px;line-height:1.4;color:{NAVY};">{text}</p>'


def cta(text, ic="bookmark"):
    return f'''<div style="display:flex;align-items:center;gap:11px;background:{PETROL};border-radius:18px;padding:12px 15px;">
  {icon(ic, 34, WHITE, CORAL)}<span class="b" style="font-size:16px;font-weight:700;color:#fff;line-height:1.3;">{text}</span></div>'''


def chat(q, a):
    return f'''<div style="display:flex;flex-direction:column;gap:8px;">
  <div class="b" style="align-self:flex-end;max-width:82%;background:{PETROL};color:#fff;font-size:16.5px;font-weight:600;padding:10px 14px;border-radius:18px 18px 4px 18px;">{q}</div>
  <div class="b" style="align-self:flex-start;max-width:86%;background:{CARD};color:{NAVY};font-size:16.5px;padding:10px 14px;border-radius:18px 18px 18px 4px;">{a}</div></div>
<div class="b" style="font-size:11px;color:{NAVY};opacity:.55;margin-top:6px;">Conversa ilustrativa, não é print real.</div>'''


def grid2(items):
    cells = "".join(f'<div style="display:flex;align-items:center;gap:9px;background:{CARD};border-radius:16px;padding:11px;">{icon(ic,34)}<span class="t" style="font-size:18px;color:{NAVY};letter-spacing:-.2px;">{t}</span></div>' for ic, t in items)
    return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:9px;">{cells}</div>'


def render_block(bk):
    k = bk["type"]
    if k == "heading": return heading(bk["text"], bk.get("size", 36))
    if k == "para": return para(bk["text"], bk.get("size", 18))
    if k == "cards": return '<div style="display:flex;flex-direction:column;gap:9px;">' + "".join(card(c.get("icon", "check"), c["title"], c.get("sub"), c.get("number")) for c in bk["items"]) + "</div>"
    if k == "grid": return grid2([(i["icon"], i["title"]) for i in bk["items"]])
    if k == "chat": return chat(bk["q"], bk["a"])
    if k == "prompt": return prompt_box(bk["number"], bk["text"], bk.get("hint"))
    if k == "cta": return cta(bk["text"], bk.get("icon", "bookmark"))
    if k == "swipe": return f'<div style="display:flex;align-items:center;gap:8px;margin-top:4px;">{rays(24)}<span class="b" style="font-size:17px;font-weight:700;color:{CORAL};">{bk.get("text","Arraste para o lado")}</span></div>'
    if k == "closing":
        import re
        t = re.sub(r"\*(.+?)\*", f'<span style="color:{CORAL};">\\1</span>', bk["text"])
        return f'<p class="t" style="font-size:{bk.get("size",18)}px;line-height:1.3;color:{PETROL};letter-spacing:-.2px;margin-top:6px;">{t}</p>'
    if k == "spacer": return f'<div style="flex:1;"></div>'
    raise ValueError(k)


def slide(i, total, spec):
    center = spec.get("center", False)
    body = "".join(render_block(b) for b in spec["blocks"])
    justify = "center" if center else "flex-start"
    swipe = "" if i == total - 1 else f'''<div style="position:absolute;bottom:16px;right:18px;z-index:6;display:flex;align-items:center;gap:7px;background:{CORAL};color:#fff;border-radius:24px;padding:9px 15px 9px 18px;border:3px solid {CREAM};box-shadow:0 3px 10px rgba(16,43,63,.14);">
    <span class="t" style="font-size:17px;letter-spacing:-.2px;">Arraste</span>
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></div>'''
    return f'''<div class="slide" style="background:{CREAM};">{waves(i, i == total - 1)}
  <div style="position:absolute;inset:0;padding:20px 30px 52px;display:flex;flex-direction:column;z-index:2;">
    <div style="margin-bottom:16px;">{lockup()}</div>
    <div style="flex:1;display:flex;flex-direction:column;justify-content:{justify};gap:10px;">{body}</div></div>
  {swipe}</div>'''


def build(spec, out):
    total = len(spec["slides"])
    slides = "".join(slide(i, total, s) for i, s in enumerate(spec["slides"]))
    css = font_faces() + f"""
*{{margin:0;padding:0;box-sizing:border-box;}}
body{{background:#e9e4de;display:flex;justify-content:center;padding:30px 0;font-family:'Nunito Sans',sans-serif;}}
.t{{font-family:'Nunito',sans-serif;font-weight:900;}} .b{{font-family:'Nunito Sans',sans-serif;}}
.ig-frame{{width:{W}px;background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 8px 30px rgba(0,0,0,.12);}}
.ig-header{{display:flex;align-items:center;gap:10px;padding:10px 12px;}} .ig-header b{{font-size:14px;color:#111;}} .ig-header small{{display:block;font-size:11px;color:#777;}}
.carousel-viewport{{width:{W}px;height:{H}px;overflow:hidden;position:relative;cursor:grab;}}
.carousel-track{{display:flex;height:100%;transition:transform .35s ease;}}
.slide{{width:{W}px;height:{H}px;flex:none;position:relative;overflow:hidden;}}
.ig-dots{{display:flex;justify-content:center;gap:5px;padding:10px 0 4px;}} .ig-dots span{{width:6px;height:6px;border-radius:50%;background:#ccc;}} .ig-dots span.on{{background:#0095f6;}}
.ig-actions{{display:flex;gap:14px;padding:6px 12px;font-size:22px;}} .ig-caption{{padding:4px 12px 14px;font-size:13px;color:#111;line-height:1.4;}}"""
    html = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>{spec['title']}</title><style>{css}</style></head><body>
<div class="ig-frame">
  <div class="ig-header"><div style="width:34px;height:34px;border-radius:50%;background:{PETROL};display:flex;align-items:center;justify-content:center;">{symbol(28, False)}</div><div><b>iacomprosa</b><small>IA em conversa simples</small></div></div>
  <div class="carousel-viewport"><div class="carousel-track">{slides}</div></div>
  <div class="ig-dots">{''.join('<span></span>' for _ in range(total))}</div>
  <div class="ig-actions">♡ &nbsp;💬 &nbsp;➤ <span style="margin-left:auto;">🔖</span></div>
  <div class="ig-caption"><b>iacomprosa</b> {spec.get('caption','')}</div>
</div>
<script>
const track=document.querySelector('.carousel-track'),vp=document.querySelector('.carousel-viewport'),dots=[...document.querySelectorAll('.ig-dots span')];let idx=0,sx=null;
function go(i){{idx=Math.max(0,Math.min({total-1},i));track.style.transform='translateX('+(-idx*{W})+'px)';dots.forEach((d,k)=>d.classList.toggle('on',k===idx));}}
vp.addEventListener('pointerdown',e=>sx=e.clientX);vp.addEventListener('pointerup',e=>{{if(sx===null)return;const dx=e.clientX-sx;if(Math.abs(dx)>30)go(idx+(dx<0?1:-1));else go(idx+(e.offsetX>{W//2}?1:-1));sx=null;}});
document.addEventListener('keydown',e=>{{if(e.key==='ArrowRight')go(idx+1);if(e.key==='ArrowLeft')go(idx-1);}});go(0);
</script></body></html>"""
    Path(out).write_text(html, encoding="utf-8")
    return total


if __name__ == "__main__":
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    n = build(spec, sys.argv[2])
    print(f"ok {n} slides -> {sys.argv[2]}")
