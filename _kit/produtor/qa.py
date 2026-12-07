"""Checagem automática de layout (carrossel e reel). Roda dentro do Playwright antes de salvar.
Regras:
  1. Texto nunca encosta em decoração (ondas .deco) — teste ponto a ponto no desenho real.
  2. Decoração (.deco) não pode ter proporção diferente do viewBox (senão sobra faixa na borda).
  3. Decoração ancorada na borda tem que tocar a borda (sem fresta).
  4. Texto não sai da tela.
  6. Texto não fica cortado por overflow (campo de digitação marcado data-rolagem é exceção).
  5. Nada de sombra borrada grande (blur > 12px) — suja o fundo creme.
Uso: problemas = await checar(page, W, H, rotulo)  -> lista de strings ([] = ok)
"""

JS = r"""
([W, H, MARGEM]) => {
  const erros = [];
  const vis = el => { for (let e = el; e && e.nodeType === 1; e = e.parentElement) {
      const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) < 0.05) return false; }
    return true; };
  const naTela = r => r.right > 0 && r.left < W && r.bottom > 0 && r.top < H && r.width > 0 && r.height > 0;
  const decos = [...document.querySelectorAll('svg.deco')].filter(s => vis(s) && naTela(s.getBoundingClientRect()));
  // 2 e 3: proporção e encaixe na borda
  for (const s of decos) {
    const r = s.getBoundingClientRect(), vb = s.viewBox.baseVal;
    if (vb && vb.width) {
      const a1 = vb.width / vb.height, a2 = r.width / r.height;
      if (Math.abs(a1 - a2) / a1 > 0.01 && s.getAttribute('preserveAspectRatio') !== 'none')
        erros.push(`onda distorcida/encolhida (viewBox ${vb.width}x${vb.height}, caixa ${r.width.toFixed(0)}x${r.height.toFixed(0)}) — sobra fresta na borda`);
    }
    const st = s.style;
    if (st.right !== '' && r.right < W - 0.5) erros.push(`onda não encosta na borda direita (falta ${(W - r.right).toFixed(1)}px)`);
    if (st.bottom !== '' && r.bottom < H - 0.5) erros.push(`onda não encosta na borda inferior`);
  }
  // 1 e 4: texto
  const paths = decos.flatMap(s => [...s.querySelectorAll('path,circle,ellipse,rect,polygon')]);
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = tw.nextNode())) {
    if (!n.textContent.trim() || n.parentElement.closest('svg') || !vis(n.parentElement)) continue;
    const rol = n.parentElement.closest('[data-rolagem]');
    const rg = document.createRange(); rg.selectNodeContents(n);
    for (const r of rg.getClientRects()) {
      if (!naTela(r)) continue;
      const txt = n.textContent.trim().slice(0, 30);
      if (!rol && (r.left < 0 || r.right > W + 0.5)) erros.push(`texto sai da tela: "${txt}"`);
      let bate = false;
      for (let i = 0; i <= 6 && !bate; i++) for (let j = 0; j <= 3 && !bate; j++) {
        const x = r.left - MARGEM + (r.width + 2 * MARGEM) * i / 6, y = r.top - MARGEM + (r.height + 2 * MARGEM) * j / 3;
        for (const p of paths) {
          const m = p.getScreenCTM(); if (!m) continue;
          const pt = new DOMPoint(x, y).matrixTransform(m.inverse());
          if (p.isPointInFill(pt)) { bate = true; break; }
        }
      }
      if (bate) erros.push(`texto encosta na onda: "${txt}"`);
    }
  }
  // 6: texto cortado (overflow escondido), exceto campos marcados data-rolagem
  for (const e of document.querySelectorAll('body *')) {
    if (e.closest('svg') || e.closest('[data-rolagem]') || !vis(e) || !naTela(e.getBoundingClientRect())) continue;
    const cs = getComputedStyle(e);
    if ((cs.overflow + cs.overflowX).includes('hidden') && e.scrollWidth > e.clientWidth + 1 && e.textContent.trim() && e.children.length === 0)
      erros.push(`texto cortado: "${e.textContent.trim().slice(0, 30)}"`);
  }
  // 5: sombra borrada
  for (const e of document.querySelectorAll('body *')) {
    const bs = getComputedStyle(e).boxShadow;
    if (!bs || bs === 'none' || !vis(e) || !naTela(e.getBoundingClientRect())) continue;
    const nums = (bs.match(/-?\d+(\.\d+)?px/g) || []).map(parseFloat);
    if (nums.length >= 3 && nums[2] > 12) erros.push(`sombra borrada grande (${nums[2]}px) em <${e.tagName.toLowerCase()} ${e.id ? '#' + e.id : ''}>`);
  }
  return [...new Set(erros)];
}
"""


async def checar(page, W, H, rotulo="", margem=6):
    erros = await page.evaluate(JS, [W, H, margem])
    return [f"{rotulo}: {e}" for e in erros]
