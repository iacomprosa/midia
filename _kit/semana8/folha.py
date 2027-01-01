import glob
from PIL import Image
for r in "123":
    f=sorted(glob.glob(f"p{r}/*.png")); s=Image.new("RGB",(6*310,2*550),"white")
    for i,x in enumerate(f): s.paste(Image.open(x).convert("RGB").resize((302,537)),(i%6*310,i//6*550))
    s.save(f"p{r}.png")
f=["out_c1/c1_01.png","out_c2/c2_01.png","r1_capa.png","r2_capa.png","r3_capa.png","out_c1/c1_story.png"]
s=Image.new("RGB",(6*310,550),"white")
for i,x in enumerate(f): im=Image.open(x).convert("RGB"); s.paste(im.resize((302,302*im.height//im.width)),(i*310,0))
s.save("capas.png")
