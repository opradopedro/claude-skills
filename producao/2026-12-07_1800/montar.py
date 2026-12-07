# v166: fotos reais do dirigivel Vice City da Goodyear (post da Rockstar, via GTA BOOM 07/12) nas falas do dirigivel + b-roll no resto.
import json
from PIL import Image, ImageFilter
def comp(img, box, name, maxw=1040, maxh=900, cy=640):
    im = Image.open(img).convert('RGB'); c = im.crop(box)
    bg = c.resize((1080, int(1080 * c.height / c.width)) if c.width/c.height < 1080/1920 else (int(1920 * c.width / c.height), 1920))
    bg = bg.crop(((bg.width-1080)//2, (bg.height-1920)//2, (bg.width-1080)//2+1080, (bg.height-1920)//2+1920)).filter(ImageFilter.GaussianBlur(40))
    bg = Image.eval(bg, lambda v: int(v*0.6))
    s = min(maxw / c.width, maxh / c.height); c = c.resize((int(c.width*s), int(c.height*s)), Image.LANCZOS)
    bg.paste(c, ((1080-c.width)//2, cy - c.height//2)); p = f'cenas/{name}.jpg'; bg.save(p, quality=95); return p
F = None
A, B, C = (0, 0, 640, 1080), (640, 0, 1280, 1080), (1280, 0, 1920, 1080)
troca = {0: ('blimp1.jpg', A, dict(maxw=1080, maxh=1700, cy=930)),
         2: ('nascar.jpg', F, {}), 3: ('blimp1.jpg', C, dict(maxw=1080, maxh=1700, cy=930)),
         4: ('nascar.jpg', F, {}), 5: ('blimp1.jpg', A, dict(maxw=1080, maxh=1700, cy=930)),
         6: ('atomic.jpg', F, {}), 9: ('blimp1.jpg', B, dict(maxw=1080, maxh=1700, cy=930)),
         11: ('blimp1.jpg', F, {}), 12: ('atomic.jpg', (840, 330, 1340, 700), dict(maxw=1080, maxh=1700, cy=930))}
broll = {}
cfg = json.load(open('config.json'))
for i, sc in enumerate(cfg['scenes']):
    if i in troca:
        img, box, kw = troca[i]
        if box is F: sc.update({'src': img, 'cx': 0.5, 'ss': 0.0, 'pan': {2: -1, 4: 1, 6: 1, 11: -1}[i], 'layout': 'full'}); continue
        sc.update({'src': comp(img, box, f'c{i:02d}', **kw), 'cx': 0.5, 'ss': 0.0, 'pan': 0, 'layout': 'full'})
    if i in broll:
        sc['src'] = sc['src'].rsplit('/', 1)[0] + '/' + broll[i]
json.dump(cfg, open('config.json', 'w'), ensure_ascii=False, indent=1)
print('ok')
