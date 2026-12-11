import sys, asyncio, base64; sys.path.insert(0,'/home/claude/k/produtor')
from capas_lib import *
def story_reel(capa):
    im="data:image/png;base64,"+base64.b64encode(open(capa,'rb').read()).decode()
    return f'''<div id="cv" style="width:360px;height:640px;position:relative;overflow:hidden;background:{P}">
 <div class="t" style="position:absolute;top:56px;left:0;right:0;text-align:center;font-size:34px;line-height:1.05;color:#fff">Vídeo novo<br><span style="color:{C}">no perfil</span></div>
 <img src="{im}" style="position:absolute;top:150px;left:72px;width:216px;height:384px;border-radius:14px;border:3px solid #FFF7EF;box-shadow:0 8px 24px rgba(0,0,0,.25)">
 <div class="t" style="position:absolute;top:556px;left:0;right:0;text-align:center;font-size:19px;color:#fff">Toque no nosso nome e veja.</div></div>'''
async def main():
    for c,o in zip(sys.argv[1::2], sys.argv[2::2]): await render(story_reel(c),360,640,o)
asyncio.run(main())
