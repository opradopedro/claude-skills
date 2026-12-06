# v162: fotos oficiais da colecao GTA VI (Rockstar Store, via GTA BOOM) nas falas dos produtos + b-roll no resto.
import json
from PIL import Image, ImageFilter
def comp(img, box, name, maxw=1040, maxh=900, cy=640):
    im = Image.open(img).convert('RGB'); c = im.crop(box)
    bg = c.resize((1080, int(1080 * c.height / c.width)) if c.width/c.height < 1080/1920 else (int(1920 * c.width / c.height), 1920))
    bg = bg.crop(((bg.width-1080)//2, (bg.height-1920)//2, (bg.width-1080)//2+1080, (bg.height-1920)//2+1920)).filter(ImageFilter.GaussianBlur(40))
    bg = Image.eval(bg, lambda v: int(v*0.6))
    s = min(maxw / c.width, maxh / c.height); c = c.resize((int(c.width*s), int(c.height*s)), Image.LANCZOS)
    bg.paste(c, ((1080-c.width)//2, cy - c.height//2)); p = f'cenas/{name}.jpg'; bg.save(p, quality=95); return p
F = (0, 0, 1920, 1080)
troca = {1: ('merch1.jpg', F), 2: ('merch2.jpg', F), 8: ('merch1.jpg', (1040, 480, 1920, 1080)),
         9: ('merch1.jpg', (1040, 0, 1920, 1080)), 10: ('merch1.jpg', (1280, 60, 1920, 620)),
         12: ('merch1.jpg', (0, 880, 1000, 1070)), 14: ('merch1.jpg', (0, 0, 720, 900)),
         15: ('merch1.jpg', (40, 40, 680, 560)), 19: ('merch2.jpg', (440, 80, 1260, 1080))}
broll = {4: 'tJbzMqJGH4k_300.mp4', 13: 'tJbzMqJGH4k_320.mp4', 6: 'tJbzMqJGH4k_330.mp4', 11: 'tJbzMqJGH4k_280.mp4'}
cfg = json.load(open('config.json'))
for i, sc in enumerate(cfg['scenes']):
    if i in troca:
        img, box = troca[i]
        if box == F: sc.update({'src': img, 'cx': 0.5, 'ss': 0.0, 'pan': 1 if i == 1 else -1, 'layout': 'full'}); continue
        sc.update({'src': comp(img, box, f'c{i:02d}'), 'cx': 0.5, 'ss': 0.0, 'pan': 0, 'layout': 'full'})
    if i in broll:
        sc['src'] = sc['src'].rsplit('/', 1)[0] + '/' + broll[i]
json.dump(cfg, open('config.json', 'w'), ensure_ascii=False, indent=1)
print('ok')
