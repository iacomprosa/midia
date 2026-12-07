"""Renderiza reel HTML (setTime) em frames PNG 1080x1920. Uso: render.py html outdir fps dur [t1 t2 ...para prévia]"""
import asyncio, sys
from pathlib import Path
from playwright.async_api import async_playwright
sys.path.insert(0, str(Path(__file__).parent))
from qa import checar

html, out, fps, dur = Path(sys.argv[1]), Path(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
only = [float(x) for x in sys.argv[5:]]
out.mkdir(parents=True, exist_ok=True)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 360, "height": 640}, device_scale_factor=3)
        await pg.set_content(html.read_text(encoding="utf-8"), wait_until="load")
        await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400)
        erros = []
        for k in range(int(dur * 2) + 1):
            await pg.evaluate(f"setTime({k/2})")
            erros += await checar(pg, 360, 640, f"{k/2:.1f}s")
        if erros:
            grupo = {}
            for e in erros:
                t, msg = e.split(": ", 1); grupo.setdefault(msg, []).append(t)
            print("QA REPROVOU:\n  " + "\n  ".join(f"{m}  [em {v[0]}–{v[-1]}]" for m, v in grupo.items())); await b.close(); sys.exit(1)
        times = only or [i / fps for i in range(int(dur * fps))]
        for k, t in enumerate(times):
            await pg.evaluate(f"setTime({t})")
            await pg.screenshot(path=str(out / (f"t{t:05.2f}.png" if only else f"f{k:05d}.png")))
        await b.close()
    print("ok", len(times))
asyncio.run(main())
