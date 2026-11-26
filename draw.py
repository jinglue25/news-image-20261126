from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


SIZE = 1024
ROOT = Path(__file__).resolve().parent
FONT_DIR = Path('/usr/share/fonts/truetype/dejavu')
INK = '#20201e'
PAPER = '#faf8f1'
MARGIN = 54
WIDTH = SIZE - 2 * MARGIN

STORIES = [
    (
        'US TARGETS CHINA, EU AND JAPAN WITH NEW TARIFFS',
        'Washington cites global overcapacity as it prepares fresh tariffs on 14 trading partners, and Southeast Asia pushes back.',
    ),
    (
        'COURT BLOCKS TRUMP BIRTHRIGHT CITIZENSHIP ORDER',
        "A second federal judge blocks the president's newest executive order curtailing birthright citizenship.",
    ),
    (
        'SPANISH ECONOMIST TO LEAD THE EUROPEAN CENTRAL BANK',
        'Pablo Hernandez de Cos, a consensus-builder, will succeed Christine Lagarde as ECB chief.',
    ),
    (
        'UK NET MIGRATION FALLS TO LOWEST SINCE 1997',
        'Net migration drops to 77,000, the lowest annual level in nearly 30 years.',
    ),
    (
        'IRANIAN DRONE STRIKE KILLS TWO ITALIANS IN KUWAIT',
        'Two Italian citizens were killed by drone strike debris in Kuwait, officials in Rome say.',
    ),
]


def font(size, bold=False):
    name = 'DejaVuSerif-Bold.ttf' if bold else 'DejaVuSerif.ttf'
    return ImageFont.truetype(str(FONT_DIR / name), size)


def wrap(text, face, width=WIDTH):
    lines = []
    line = ''
    for word in text.split():
        candidate = f'{line} {word}' if line else word
        if line and face.getlength(candidate) > width:
            lines.append(line)
            line = word
        else:
            line = candidate
    if line:
        lines.append(line)
    return lines


def centered(draw, text, y, face):
    draw.text((SIZE / 2, y), text, font=face, fill=INK, anchor='mt')


def main():
    image = Image.new('RGB', (SIZE, SIZE), PAPER)
    draw = ImageDraw.Draw(image)
    draw.line((MARGIN, 32, SIZE - MARGIN, 32), fill=INK, width=2)
    centered(draw, 'THE DAILY SIGNAL', 49, font(64, bold=True))
    draw.line((MARGIN, 130, SIZE - MARGIN, 130), fill=INK, width=3)
    centered(draw, 'THURSDAY 26 NOVEMBER 2026', 148, font(21))
    draw.line((MARGIN, 184, SIZE - MARGIN, 184), fill=INK, width=1)

    top, bottom = 198, 938
    headline_size, subline_size = 32, 21
    while True:
        headline_font = font(headline_size, bold=True)
        subline_font = font(subline_size)
        headline_step = sum(headline_font.getmetrics()) + 2
        subline_step = sum(subline_font.getmetrics()) + 2
        layouts = []
        for headline, subline in STORIES:
            heads = wrap(headline, headline_font)
            subs = wrap(subline, subline_font)
            height = len(heads) * headline_step + 7 + len(subs) * subline_step
            layouts.append((heads, subs, height))
        content_height = sum(layout[2] for layout in layouts)
        if content_height + 4 * 24 <= bottom - top:
            break
        headline_size -= 1
        subline_size -= 1
        if subline_size < 1:
            raise RuntimeError('Unable to fit all five stories on the page')

    gap = (bottom - top - content_height) / 4
    y = float(top)
    for index, (heads, subs, height) in enumerate(layouts):
        for line in heads:
            draw.text((MARGIN, round(y)), line, font=headline_font, fill=INK, anchor='lt')
            y += headline_step
        y += 7
        for line in subs:
            draw.text((MARGIN, round(y)), line, font=subline_font, fill=INK, anchor='lt')
            y += subline_step
        if index < len(layouts) - 1:
            rule_y = round(y + gap / 2)
            draw.line((MARGIN, rule_y, SIZE - MARGIN, rule_y), fill=INK, width=1)
            y += gap

    draw.line((MARGIN, 958, SIZE - MARGIN, 958), fill=INK, width=2)
    centered(draw, 'Sources: Japan Times - SCMP - BBC - Al Jazeera - The Hindu', 976, font(17))
    image.save(ROOT / 'entry.png', optimize=True)


if __name__ == '__main__':
    main()
