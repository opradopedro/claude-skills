import json
from PIL import Image, ImageFilter
def comp(img, box, name, maxw=1080, maxh=1700, cy=930):
    im = Image.open(img).convert('RGB'); c = im.crop(box)
    bg = c.resize((1080, int(1080 * c.height / c.width)) if c.width/c.height < 1080/1920 else (int(1920 * c.width / c.height), 1920))
    bg = bg.crop(((bg.width-1080)//2, (bg.height-1920)//2, (bg.width-1080)//2+1080, (bg.height-1920)//2+1920)).filter(ImageFilter.GaussianBlur(40))
    bg = Image.eval(bg, lambda v: int(v*0.6))
    s = min(maxw / c.width, maxh / c.height); c = c.resize((int(c.width*s), int(c.height*s)), Image.LANCZOS)
    bg.paste(c, ((1080-c.width)//2, cy - c.height//2)); p = f'cenas/{name}.jpg'; bg.save(p, quality=95); return p
# v186: prints do artigo do GamingBible (menu da rádio CircoLoco, Jason ouvindo no carro, pântano, mapa do Gullet Marsh)
troca = {3: ('img/faixa.png', (420, 0, 1500, 1080)), 4: ('img/faixa.png', (640, 20, 1280, 320)),
         5: ('img/ouvindo.png', (100, 0, 1180, 1080)), 7: ('img/hero.png', (0, 0, 960, 1080)),
         11: ('img/ouvindo.png', (840, 0, 1920, 1080)), 12: ('img/pantano.png', (420, 0, 1500, 1080)),
         16: ('img/hero.png', (960, 0, 1920, 1080)), 17: ('img/gullet.png', (380, 120, 1400, 1080))}
broll = {1: 'tJbzMqJGH4k_300.mp4', 9: 'tJbzMqJGH4k_330.mp4', 13: 'tJbzMqJGH4k_280.mp4'}
cfg = json.load(open('config.json'))
for i, sc in enumerate(cfg['scenes']):
    if i in troca:
        f, box = troca[i]
        sc.update({'src': comp(f, box, f'c{i:02d}', **({'cy': 600, 'maxh': 700} if i == 4 else {})), 'cx': 0.5, 'ss': 0.0, 'pan': 0, 'layout': 'full'})
    if i in broll:
        sc['src'] = sc['src'].rsplit('/', 1)[0] + '/' + broll[i]
json.dump(cfg, open('config.json', 'w'), ensure_ascii=False, indent=1)
print('ok')
