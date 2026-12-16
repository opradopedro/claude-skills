import json
from PIL import Image, ImageFilter
def comp(img, box, name, maxw=1080, maxh=1700, cy=930):
    im = Image.open(img).convert('RGB'); c = im.crop(box)
    bg = c.resize((1080, int(1080 * c.height / c.width)) if c.width/c.height < 1080/1920 else (int(1920 * c.width / c.height), 1920))
    bg = bg.crop(((bg.width-1080)//2, (bg.height-1920)//2, (bg.width-1080)//2+1080, (bg.height-1920)//2+1920)).filter(ImageFilter.GaussianBlur(40))
    bg = Image.eval(bg, lambda v: int(v*0.6))
    s = min(maxw / c.width, maxh / c.height); c = c.resize((int(c.width*s), int(c.height*s)), Image.LANCZOS)
    bg.paste(c, ((1080-c.width)//2, cy - c.height//2)); p = f'cenas/{name}.jpg'; bg.save(p, quality=95); return p
# v185: prints do guia do GamingBible (mapa Waning Sands, Blista 85 na mansão, placa FLX PWRD, carro modificado)
troca = {8: ('img/mansao.png', (0, 0, 960, 1080)), 9: ('img/mansao.png', (960, 0, 1920, 1080)),
         10: ('img/placa.png', (0, 0, 960, 1080)), 11: ('img/mod.png', (240, 0, 1680, 540)),
         12: ('img/mod.png', (240, 540, 1680, 1080)), 13: ('img/placa.png', (960, 0, 1920, 1080)),
         14: ('img/placa.png', (1180, 330, 1700, 750))}
broll = {15: 'tJbzMqJGH4k_300.mp4', 17: 'tJbzMqJGH4k_280.mp4'}
cfg = json.load(open('config.json'))
for i, sc in enumerate(cfg['scenes']):
    if i in troca:
        f, box = troca[i]
        sc.update({'src': comp(f, box, f'c{i:02d}'), 'cx': 0.5, 'ss': 0.0, 'pan': 0, 'layout': 'full'})
    if i in broll:
        sc['src'] = sc['src'].rsplit('/', 1)[0] + '/' + broll[i]
json.dump(cfg, open('config.json', 'w'), ensure_ascii=False, indent=1)
print('ok')
