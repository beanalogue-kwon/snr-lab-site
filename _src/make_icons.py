from PIL import Image
from pathlib import Path
src = Image.open('_src/assets/home/01.png').convert('RGBA')
out = Path('_src/static/icons'); out.mkdir(parents=True, exist_ok=True)
def pad(bg, size, ratio, name):
    canvas = Image.new('RGBA', (size, size), bg)
    w = int(size * ratio)
    im = src.copy(); im.thumbnail((w, w), Image.LANCZOS)
    canvas.alpha_composite(im, ((size - im.width)//2, (size - im.height)//2))
    canvas.convert('RGB').save(out/name, optimize=True)
pad((244,243,238,255), 192, 0.86, 'icon-192.png')
pad((244,243,238,255), 512, 0.86, 'icon-512.png')
pad((24,44,46,255), 512, 0.62, 'icon-maskable-512.png')
pad((244,243,238,255), 180, 0.88, 'icon-180.png')
print('ok')
