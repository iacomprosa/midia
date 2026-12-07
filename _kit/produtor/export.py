"""Exporta cada slide do HTML em PNG 1080×1350. Uso: python3 export.py <carrossel.html> <pasta_saida> <prefixo>"""
import asyncio, sys
from pathlib import Path
from playwright.async_api import async_playwright
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
from qa import checar

HTML, OUT, PREFIX = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
OUT.mkdir(parents=True, exist_ok=True)
W, H = 420, 525


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        page = await b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1080 / W)
        await page.set_content(HTML.read_text(encoding="utf-8"), wait_until="load")
        await page.evaluate("document.fonts.ready")
        await page.wait_for_timeout(600)
        total = await page.evaluate("document.querySelectorAll('.slide').length")
        await page.evaluate("""() => {
          document.querySelectorAll('.ig-header,.ig-dots,.ig-actions,.ig-caption').forEach(e=>e.style.display='none');
          document.querySelector('.ig-frame').style.cssText='width:420px;height:525px;border-radius:0;box-shadow:none;overflow:hidden;margin:0;';
          document.body.style.cssText='padding:0;margin:0;display:block;overflow:hidden;';}""")
        files = []
        erros = []
        for i in range(total):
            await page.evaluate("(i)=>{const t=document.querySelector('.carousel-track');t.style.transition='none';t.style.transform='translateX('+(-i*420)+'px)';}", i)
            await page.wait_for_timeout(150)
            erros += await checar(page, W, H, f"slide {i+1}")
            f = OUT / f"{PREFIX}_{i+1:02d}.png"
            await page.screenshot(path=str(f), clip={"x": 0, "y": 0, "width": W, "height": H})
            files.append(f)
        await b.close()
    if erros:
        print("QA REPROVOU:\n  " + "\n  ".join(erros)); sys.exit(1)
    # folha de contato
    ims = [Image.open(f) for f in files]
    s = 0.28
    th = [im.resize((int(im.width * s), int(im.height * s))) for im in ims]
    cols = 4
    rows = (len(th) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (th[0].width + 10) + 10, rows * (th[0].height + 10) + 10), "white")
    for k, t in enumerate(th):
        sheet.paste(t, ((k % cols) * (t.width + 10) + 10, (k // cols) * (t.height + 10) + 10))
    sheet.save(OUT / f"{PREFIX}_visao-geral.png")
    print(f"ok {total} slides em {OUT}")

asyncio.run(main())
