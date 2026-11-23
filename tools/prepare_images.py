"""Make the website's images from the original captures (run on the maintainer's computer; needs
Pillow: py -3 -m pip install pillow). Writes into static/img/; commit the results.

    py -3 tools\\prepare_images.py

Sources (outside this repository, never copied in whole):
  ..\\qash_compass_icon_approved.png                                  the approved app icon
  ..\\Desktop_Releases\\Store_3.3.0_assets-fix\\store_screenshots\\     Windows 3.3.0 (released)
  ..\\Store_Assets\\Windows\\3.4.0\\Screenshots\\original-captures\\     Windows 3.4.0 (preview)
  ..\\Store_Assets\\Android\\1.1.0\\Screenshots\\original-captures\\     Android 1.1.0 (preview)
Full-size images are lossless WebP (text stays sharp); thumbnails are half size.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE.parent
OUT = SITE / 'static' / 'img'

SETS = {
    'windows-3.3': (ROOT / 'Desktop_Releases' / 'Store_3.3.0_assets-fix' / 'store_screenshots', 683),
    'windows-3.4': (ROOT / 'Store_Assets' / 'Windows' / '3.4.0' / 'Screenshots' / 'original-captures', 683),
    'android-1.1': (ROOT / 'Store_Assets' / 'Android' / '1.1.0' / 'Screenshots' / 'original-captures', 360),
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
