"""Render rápido: quadro igual ao anterior é reaproveitado. Uso: fast.py html pasta dur [parte/total]"""
import asyncio,sys,hashlib,os
from pathlib import Path
from playwright.async_api import async_playwright
sys.path.insert(0,'/home/claude/k/produtor')
from qa import checar
html,out,dur=sys.argv[1],Path(sys.argv[2]),float(sys.argv[3]); a,b=map(int,(sys.argv[4] if len(sys.argv)>4 else "0/1").split("/"))
out.mkdir(exist_ok=True); n=int(dur*30); ini,fim=n*a//b,n*(a+1)//b
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await br.new_page(viewport={"width":360,"height":640},device_scale_factor=3)
        await pg.set_content(Path(html).read_text(),wait_until="load"); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400)
        ult=None;arq=None;d=0;er=[]
        for i in range(ini,fim):
            h=await pg.evaluate(f"(setTime({i/30}),document.getElementById('stage').innerHTML.replace(/base64,[^\"]+/g,''))"); h=hashlib.md5(h.encode()).digest()
            f=out/f"f{i:05d}.jpg"
            if h==ult: os.link(arq,f)
            else:
                if i%15==0 or d%12==0: er+=await checar(pg,360,640,f"{i/30:.1f}s")
                await pg.screenshot(path=str(f),type="jpeg",quality=96); ult,arq=h,f; d+=1
        await br.close(); print(html,a,"quadros",fim-ini,"distintos",d,"QA",er or "ok")
asyncio.run(main())
