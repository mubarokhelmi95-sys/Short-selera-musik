"""HOOK / INTRO RESMI SELERA MUSIK. Pakai apa adanya, ganti bahan dan teks saja.

    from hook_selera_musik import Hook
    hook = Hook(cutout_rgba, face_x, ('KATA NETIZEN', 'EMAK LU NOH', 'NYANYI OASIS'))
    frame = hook.frame(latar_720x1280, t)    # t = detik sejak awal hook, hasil RGBA

cutout_rgba : PIL RGBA orang yang sudah dihapus latarnya.
face_x      : posisi x tengah WAJAH pada gambar cutout asli (piksel).
latar       : frame video momen terbaik yang sedang berjalan.
"""
import os
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 720, 1280
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Font', 'Anton-Regular.ttf')
HEAD_TOP = 255                      # puncak kepala/peci/kerudung di layar
TEXT = ((92, 430, '#ffd800', 640, .25),    # tinggi, lebar maks, warna, y tengah, muncul
        (132, 480, 'white', 758, .45),
        (92, 430, '#ffd800', 876, .65))

def outline(t, r=9):
    pad = r + 4
    a = np.zeros((t.height + 2*pad, t.width + 2*pad), np.uint8)
    a[pad:-pad, pad:-pad] = np.array(t.getchannel('A'))
    m = cv2.dilate(np.where(a > 100, 255, 0).astype(np.uint8),
                   cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1, 2*r+1)))
    b = Image.new('RGBA', (a.shape[1], a.shape[0]), 'white')
    b.putalpha(Image.fromarray(cv2.GaussianBlur(m, (3, 3), 0)))
    b.alpha_composite(t, (pad, pad))
    return b

def glow(t):
    pad = 60
    a = Image.new('L', (t.width + 2*pad, t.height + 2*pad))
    a.paste(t.getchannel('A'), (pad, pad))
    a = a.filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(16))
    a = a.point(lambda v: min(255, int(v*1.15)))
    b = Image.new('RGBA', a.size, (0, 0, 0, 0))
    b.putalpha(a)
    b.alpha_composite(t, (pad, pad))
    return b

def title(text, h, maxw, fill):
    f = ImageFont.truetype(FONT, 200)
    bb = f.getbbox(text, stroke_width=8)
    im = Image.new('RGBA', (bb[2]-bb[0], bb[3]-bb[1]))
    ImageDraw.Draw(im).text((-bb[0], -bb[1]), text, font=f, fill=fill,
                            stroke_width=8, stroke_fill='black')
    return glow(im.resize((min(int(im.width*h/im.height), maxw), h), Image.LANCZOS))

def ease(p):
    p = min(1, max(0, p))
    return 1 + 2.7*(p-1)**3 + 1.7*(p-1)**2

def put(c, im, cx, cy, s=1):
    if s <= .02:
        return
    if s != 1:
        im = im.resize((max(1, int(im.width*s)), max(1, int(im.height*s))), Image.BILINEAR)
    c.paste(im, (int(cx - im.width/2), int(cy - im.height/2)), im)

class Hook:
    def __init__(self, cutout, face_x, lines):
        box = cutout.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox()
        cut = cutout.crop(box)
        s = (H - HEAD_TOP) / cut.height      # orang besar, bawahnya mentok layar
        self.man = outline(cut.resize((int(cut.width*s), int(cut.height*s)), Image.LANCZOS))
        self.x = W/2 - (face_x - box[0])*s + self.man.width/2 - 13   # wajah di tengah
        self.y = H + 16 - self.man.height/2
        self.titles = [(title(t, h, w, col), y, t0)
                       for t, (h, w, col, y, t0) in zip(lines, TEXT)]

    def frame(self, latar, t):
        c = latar.convert('RGBA')
        if t > .8:
            c = c.convert('RGB').filter(ImageFilter.GaussianBlur(min(7, (t-.8)*20)))
            c = c.point(lambda v: v*8//10).convert('RGBA')
        rise = 1 - (1 - min(1, max(0, (t-.05)/.4)))**3
        put(c, self.man, self.x, self.y + (1-rise)*1000)
        for im, y, t0 in self.titles:
            if t >= t0:
                put(c, im, W/2, y, ease((t-t0)/.25))
        return c
