"""Limpia la foto de un dibujo y saca un PNG para los juegos.

Necesita Pillow y numpy:
  python3 -m venv /tmp/halex-venv && /tmp/halex-venv/bin/pip install pillow numpy

Uso:
  python dibujos.py FOTO SALIDA.png [opciones]

  --girar 90            gira la foto (antihorario) antes de nada; las hojas de nivel llegan de lado
  --papel x,y,x,y,x,y,x,y   esquinas del papel ya girado, en píxeles: arriba-izq, arriba-der, abajo-der, abajo-izq
  --caja x0,y0,x1,y1    trozo que se quiere, en fracciones (0 a 1) del papel
  --borrar x0,y0,x1,y1  zona a borrar, en fracciones del papel (se puede repetir: letreros, otros dibujos)
  --color 23308f        color de la tinta (azul boli por defecto; rojo c81828; "foto" = el color original)
  --fondo               guarda sobre blanco y sin recortar (fondos); si no, transparente y recortado (personajes)
  --max 500             lado más largo en píxeles

Ejemplo (dinosaurio del nivel 3):
  python dibujos.py img/nivel-3-pinos-original.jpg img/dinosaurio.png --girar 90 \\
    --papel 129,451,2319,472,2350,2054,57,2067 --caja .64,.25,.99,.80 --borrar .6,.745,1,1 --color c81828
"""
import argparse
import numpy as np
from PIL import Image, ImageFilter

nums = lambda s: [float(v) for v in s.split(',')]
p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument('foto'); p.add_argument('salida')
p.add_argument('--girar', type=int, default=0)
p.add_argument('--papel', type=nums)
p.add_argument('--caja', type=nums, default=[0, 0, 1, 1])
p.add_argument('--borrar', type=nums, action='append', default=[])
p.add_argument('--color', default='23308f')
p.add_argument('--fondo', action='store_true')
p.add_argument('--max', type=int, default=500)
o = p.parse_args()

im = Image.open(o.foto).convert('RGB')
if o.girar:
    im = im.rotate(o.girar, expand=True)
if o.papel:
    ax, ay, bx, by, cx, cy, dx, dy = o.papel
    m = 14  # un poco hacia dentro, para no coger la mesa
    w = int(((bx - ax) + (cx - dx)) / 2) - 2 * m
    h = int(((dy - ay) + (cy - by)) / 2) - 2 * m
    im = im.transform((w, h), Image.QUAD,
                      (ax + m, ay + m, dx + m, dy - m, cx - m, cy - m, bx - m, by + m), Image.BICUBIC)

a = np.asarray(im).astype(float)
gris = a.mean(2)
papel = np.asarray(Image.fromarray(gris.astype('uint8')).filter(ImageFilter.GaussianBlur(40))).astype(float)
tinta = np.clip((0.82 - gris / np.maximum(papel, 1)) / 0.22, 0, 1)  # 0 = papel, 1 = tinta
H, W = tinta.shape
corte = lambda b: (slice(int(b[1] * H), int(b[3] * H)), slice(int(b[0] * W), int(b[2] * W)))
for b in o.borrar:
    tinta[corte(b)] = 0

if o.color == 'foto':
    mx = a.max(2, keepdims=True)
    color = np.where(mx - a.min(2, keepdims=True) > 40, a / np.maximum(mx, 1) * 160, a * 0.8)
else:
    color = np.zeros_like(a) + [int(o.color[i:i + 2], 16) for i in (0, 2, 4)]

k, c = tinta[corte(o.caja)], color[corte(o.caja)]
if o.fondo:
    out = Image.fromarray((255 * (1 - k[..., None]) + c * k[..., None]).clip(0, 255).astype('uint8'))
else:
    ys, xs = np.where(k > .5)
    r = (slice(max(ys.min() - 15, 0), ys.max() + 15), slice(max(xs.min() - 15, 0), xs.max() + 15))
    out = Image.fromarray(np.dstack([c[r], k[r] * 255]).clip(0, 255).astype('uint8'), 'RGBA')
out.thumbnail((o.max, o.max), Image.LANCZOS)
out.save(o.salida, optimize=True)
print(o.salida, out.size)
