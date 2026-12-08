import json
from PIL import Image, ImageFilter
def comp(img, box, name, maxw=1040, maxh=900, cy=640):
    im = Image.open(img).convert('RGB'); c = im.crop(box)
    bg = c.resize((1080, int(1080 * c.height / c.width)) if c.width/c.height < 1080/1920 else (int(1920 * c.width / c.height), 1920))
    bg = bg.crop(((bg.width-1080)//2, (bg.height-1920)//2, (bg.width-1080)//2+1080, (bg.height-1920)//2+1920)).filter(ImageFilter.GaussianBlur(40))
    bg = Image.eval(bg, lambda v: int(v*0.6))
    s = min(maxw / c.width, maxh / c.height); c = c.resize((int(c.width*s), int(c.height*s)), Image.LANCZOS)
    bg.paste(c, ((1080-c.width)//2, cy - c.height//2)); p = f'cenas/{name}.jpg'; bg.save(p, quality=95); return p
# v169: imagens do artigo do GTA BOOM (sinuca oficial com o Jason; alvo de dardos GTA 6 x GTA 5) + b-roll.
SIN = (700, 0, 3840, 2160); JAS = (0, 500, 1700, 2160)
DL = (0, 0, 975, 1097); DR = (985, 0, 1950, 1097)
big = dict(maxw=1080, maxh=1700, cy=930)
troca = {0: ('sinuca.jpg', JAS), 8: ('dardos.jpg', DL), 9: ('dardos.jpg', DR), 11: ('sinuca.jpg', SIN)}
broll = {1: 'tJbzMqJGH4k_300.mp4', 12: 'tJbzMqJGH4k_320.mp4', 13: 'tJbzMqJGH4k_280.mp4'}
cfg = json.load(open('config.json'))
for i, sc in enumerate(cfg['scenes']):
    if i in troca:
        f, box = troca[i]
        sc.update({'src': comp(f, box, f'c{i:02d}', **big), 'cx': 0.5, 'ss': 0.0, 'pan': 0, 'layout': 'full'})
    if i in broll:
        sc['src'] = sc['src'].rsplit('/', 1)[0] + '/' + broll[i]
json.dump(cfg, open('config.json', 'w'), ensure_ascii=False, indent=1)
print('ok')
