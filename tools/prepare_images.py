"""Make the website's images from the original captures (run on the maintainer's computer; needs
Pillow: py -3 -m pip install pillow). Writes into static/img/; commit the results.

    py -3 tools\\prepare_images.py

Sources (outside this repository, never copied in whole):
  ..\\qash_compass_icon_approved.png                                  the approved app icon
  ..\\Store_Assets\\Windows\\3.4.1\\Website-screens\\original-captures\\  Windows 3.4.1 (released)
  ..\\Store_Assets\\Android\\1.1.2\\Website-screens\\original-captures\\  Android 1.1.2 (closed testing)
  ..\\Store_Assets\\Windows\\3.4.1\\Website-forms\\original-captures\\   Windows 3.4.1 forms
  ..\\Store_Assets\\Android\\1.1.1\\Website-forms\\original-captures\\   Android forms (unchanged in 1.1.2)
Full-size images are lossless WebP (text stays sharp); thumbnails are half size.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE.parent
OUT = SITE / 'static' / 'img'

SETS = {
    'windows-3.4.1': (ROOT / 'Store_Assets' / 'Windows' / '3.4.1' / 'Website-screens' / 'original-captures', 683),
    'android-1.1.2': (ROOT / 'Store_Assets' / 'Android' / '1.1.2' / 'Website-screens' / 'original-captures', 360),
    'windows-3.4.1-forms': (ROOT / 'Store_Assets' / 'Windows' / '3.4.1' / 'Website-forms' / 'original-captures', 360),
    'android-1.1.1-forms': (ROOT / 'Store_Assets' / 'Android' / '1.1.1' / 'Website-forms' / 'original-captures', 360),
}


def icons():
    icon = Image.open(ROOT / 'qash_compass_icon_approved.png').convert('RGBA')
    for size in (64, 180, 192, 512):
        icon.resize((size, size), Image.LANCZOS).save(OUT / f'icon-{size}.png', optimize=True)
    icon.resize((48, 48), Image.LANCZOS).save(SITE / 'static' / 'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
    # Link preview (1200 x 630): the icon and the name on the site's navy.
    card = Image.new('RGB', (1200, 630), '#10253a')
    card.paste(icon.resize((260, 260), Image.LANCZOS), (110, 185), icon.resize((260, 260), Image.LANCZOS))
    draw = ImageDraw.Draw(card)
    bold = ImageFont.truetype(r'C:\Windows\Fonts\segoeuib.ttf', 84)
    regular = ImageFont.truetype(r'C:\Windows\Fonts\segoeui.ttf', 40)
    draw.text((420, 225), 'Qash Compass', fill='white', font=bold)
    draw.text((424, 335), 'Your money, in focus.', fill='#9fe0c1', font=regular)
    draw.text((424, 395), 'A private money book for Windows and Android', fill='#c9d7e4', font=regular)
    card.save(OUT / 'og-image.png', optimize=True)


def screenshots():
    for name, (folder, thumb_width) in SETS.items():
        target = OUT / name
        target.mkdir(parents=True, exist_ok=True)
        for path in sorted(folder.glob('[0-9][0-9]*.png')):
            img = Image.open(path).convert('RGB')
            stem = path.stem.replace('_', '-')
            img.save(target / f'{stem}.webp', 'WEBP', lossless=True, method=6)
            h = round(img.height * thumb_width / img.width)
            img.resize((thumb_width, h), Image.LANCZOS).save(target / f'{stem}-small.webp', 'WEBP', quality=88,
                                                                 method=6)
            print(name, stem, img.size)


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    icons()
    screenshots()
