"""Draws the header: a trail cairn with a lit lantern, under the northern lights.

Run `python scripts/gen_art.py`. It needs numpy and Pillow. The output is the same
every time. It writes the site's four banner layers, the README header with and
without its title, and the picture for shared links.
"""

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
W, H = 1942, 809
S = 2  # shapes are drawn at twice the size, then reduced

MIDNIGHT, PETROL, RIDGE, SPRUCE = "#001423", "#011C2E", "#17303D", "#0E202C"
IVORY, MINT, TEAL, VIOLET, AMBER = "#F7E8CC", "#5EF29A", "#1F8A78", "#8A5CC7", "#F2A03D"

rng = np.random.default_rng(39)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)


def rgb(color):
    return np.array([int(color[i : i + 2], 16) for i in (1, 3, 5)], np.float32)


def noise(size, step, octaves=4):
    """Smooth 1-D noise from -1 to 1."""
    out, total = np.zeros(size, np.float32), 0
    for o in range(octaves):
        gap, weight = max(2, step / 2**o), 0.5**o
        knots = rng.uniform(-1, 1, int(size / gap) + 3)
        out += weight * np.interp(np.arange(size) / gap, np.arange(len(knots)), knots)
        total += weight
    return out / total


def field(step):
    """Smooth 2-D noise from 0 to 1."""
    small = rng.integers(0, 256, (int(H / step) + 2, int(W / step) + 2), np.uint8)
    return np.asarray(Image.fromarray(small).resize((W, H), Image.BICUBIC), np.float32) / 255


GRAIN = rng.normal(0, 1, (H, W)).astype(np.float32)
SPECKLE = 0.6 * rng.random((H, W)).astype(np.float32) + 0.4 * field(3)


def paper(color, amount=5.0):
    return np.clip(color + (GRAIN * amount)[..., None], 0, 255)


def layer(color, alpha):
    return Image.fromarray(np.dstack([paper(color), np.clip(alpha, 0, 1) * 255]).astype(np.uint8), "RGBA")


def fill(color):
    return np.ones((H, W, 1), np.float32) * rgb(color)


def canvas():
    image = Image.new("RGBA", (W * S, H * S))
    return image, ImageDraw.Draw(image)


def shrink(image):
    return image.resize((W, H), Image.LANCZOS)


def scaled(points):
    return [(x * S, y * S) for x, y in points]


# Sky: midnight, stars, and the one big light.
def sky():
    t = (yy / H)[..., None]
    out = rgb(MIDNIGHT) * (1 - t) + rgb("#062A3B") * t
    for _ in range(330):
        x, y = rng.integers(560, W - 3), int(rng.beta(1, 2) * 470) + 4
        r = rng.choice([1, 1, 1, 2])
        out[y : y + r, x : x + r] = rgb(IVORY) * rng.uniform(0.45, 1)
    bands = [
        (MINT, 330, 115, 780, 0.62, 215, 1.00),
        (VIOLET, 245, 95, 900, 2.10, 200, 0.85),
        (TEAL, 395, 60, 700, 1.30, 165, 0.75),
        (MINT, 165, 80, 1040, 3.60, 150, 0.70),
    ]
    x = np.arange(W, dtype=np.float32)
    for color, base, swing, wave, phase, tall, strength in bands:
        edge = base + swing * np.sin(x / wave * 6.28 + phase) + 30 * np.sin(x / 210 + phase * 2) - (x - 1300) * 0.14
        rays = np.clip(0.62 + 0.55 * noise(W, 26, 3) + 0.3 * noise(W, 150, 2), 0.12, 1)
        lean = np.clip(x[None, :] - (yy - edge) * 0.35, 0, W - 1).astype(int)
        up = edge[lean] - yy
        glow = np.where(up > 0, np.exp(-up / (tall * 0.42)), np.exp(up / 9)) * rays[lean]
        glow *= np.clip((x - 560) / 420, 0, 1)[None, :] * strength
        # Print ink breaks up into dots where it thins out.
        ink = np.clip(glow * 0.78 + (glow > SPECKLE) * glow * 0.4, 0, 1)[..., None]
        out = out * (1 - ink) + (rgb(color) * (0.55 + 0.45 * ink)) * ink
    return Image.fromarray(paper(out, 4).astype(np.uint8), "RGB")


# Peaks: ridges run down from the skyline, lit on the side facing the lights.
def peaks(points, rough, snow, rock, lit, shade):
    px, py = zip(*points)
    ridge = np.interp(np.arange(W), px, py) + rough * noise(W, 70, 6)
    down = yy - ridge[None, :]
    slope = np.gradient(np.convolve(np.pad(ridge, 8, "edge"), np.ones(17) / 17, "valid"))
    detail = noise(W, 34, 4)
    left = np.clip(xx - down * 0.55, 0, W - 1).astype(int)
    right = np.clip(xx + down * 0.45, 0, W - 1).astype(int)
    face = slope[left] + 0.75 * detail[right] - 0.12
    prominence = np.clip((np.max(py) - ridge) / (np.max(py) - np.min(py)), 0, 1)
    depth = snow * (0.15 + prominence) * (1 + 0.75 * noise(W, 22, 3))
    white = down < depth[None, :]
    color = np.where((face > 0)[..., None], rgb(rock), rgb(rock) * 0.68)
    color = np.where((white & (face <= 0))[..., None], rgb(shade), color)
    color = np.where((white & (face > 0))[..., None], rgb(lit), color)
    haze = np.clip(down / 330, 0, 1)[..., None] * 0.65
    color = color * (1 - haze) + rgb(PETROL) * haze
    return layer(color, down + 0.5)


def spruce(draw, x, base, tall, color, edge=None):
    wide, tiers = tall * 0.21, max(5, int(tall / 13))
    side = {-1: [], 1: []}
    for i in range(tiers):
        t = (i + 1) / tiers
        for s in side:
            reach = wide * t**0.85 * rng.uniform(0.75, 1.12)
            side[s] += [(x + s * reach, base - tall * (1 - t) * 0.95 + tall * 0.02), (x + s * reach * 0.42, base - tall * (1 - t) * 0.95 - tall * 0.012)]
    draw.polygon(scaled([(x, base - tall)] + side[1] + [(x, base + 8)] + side[-1][::-1]), fill=color)
    if edge:
        for px, py in side[1][::2]:
            draw.line(scaled([(x + (px - x) * 0.35, py - tall * 0.035), (px, py)]), fill=edge, width=S)


def forest():
    x = np.arange(W)
    hill = np.interp(x, [0, 330, 700, 1080, 1480, 1942], [655, 622, 640, 585, 560, 520]) + 9 * noise(W, 160, 4)
    near = np.interp(x, [0, 500, 900, 1300, 1942], [735, 712, 690, 668, 640]) + 8 * noise(W, 120, 4)
    image, draw = canvas()
    for tx in np.sort(rng.uniform(0, W, 190)):
        spruce(draw, tx, hill[int(tx)] + 7, rng.uniform(24, 58) * (0.75 + 0.5 * tx / W), "#0B2430")
    draw.polygon(scaled(list(zip(x, hill)) + [(W, H), (0, H)]), fill="#0D2935")

    # Contour lines swell into a wave as they reach the cairn.
    glow, pen = canvas()
    for k in range(6):
        gx = np.arange(640, 1500, 4)
        t = (gx - 640) / 860
        gy = np.interp(gx, x, hill) + 24 + k * 13 + 15 * np.sin(gx / 92 + k * 0.23) * t + 7 * np.sin(gx / 230 + k * 0.5)
        for i in range(len(gx) - 1):
            a = int(200 * np.clip(t[i] * 1.7, 0, 1) * (1 - 0.1 * k))
            pen.line(scaled([(gx[i], gy[i]), (gx[i + 1], gy[i + 1])]), fill=(94, 242, 154, a), width=3)
    image.alpha_composite(glow.filter(ImageFilter.GaussianBlur(9)))
    image.alpha_composite(glow)

    for tx in np.sort(np.r_[rng.uniform(0, 820, 34), rng.uniform(1010, 1290, 11), rng.uniform(1660, W, 22)]):
        tall = rng.uniform(55, 105) if tx < 820 else rng.uniform(105, 215)
        spruce(draw, tx, near[int(tx)] + 12, tall, "#061821", "#17404A")
    draw.polygon(scaled(list(zip(x, near)) + [(W, H), (0, H)]), fill="#061A25")
    return grain(shrink(image), 4)


def grain(image, amount):
    a = np.asarray(image).astype(np.float32)
    a[..., :3] = np.clip(a[..., :3] + (GRAIN * amount)[..., None], 0, 255)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


CX = 1470
LAMP = (CX + 4, 236)


def blob(cx, cy, rx, ry, square=2.7, wobble=0.045, n=140):
    a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    c, s = np.cos(a), np.sin(a)
    r = 1 + wobble * np.interp(a, np.linspace(0, 2 * np.pi, 13), np.r_[(k := rng.uniform(-1, 1, 12)), k[0]])
    return np.c_[cx + rx * np.sign(c) * np.abs(c) ** (2 / square) * r, cy + ry * np.sign(s) * np.abs(s) ** (2 / square) * r]


def stone(out, cx, cy, rx, ry, tint, snow=0.0):
    """One stone: warm where the lantern reaches it, mint on the edge facing the sky."""
    mask = Image.new("L", (W * S, H * S))
    ImageDraw.Draw(mask).polygon(scaled(blob(cx, cy, rx, ry)), fill=255)
    m = np.asarray(shrink(mask), np.float32) / 255
    u, v = (xx - cx) / rx, (yy - cy) / ry
    layers = 0.10 * np.sin(v * 7 + u * 2.2 + cx) + 0.18 * (field(9) - 0.5)
    light = -v * 0.55 - np.abs(u) * 0.16 + layers
    near = np.exp(-np.hypot(xx - LAMP[0], (yy - LAMP[1]) * 0.8) / 175)
    color = np.where((light > 0.02 + (SPECKLE - 0.5) * 0.5)[..., None], rgb(tint) * 1.32, rgb(tint) * 0.72)
    color = np.where((light < -0.40 + (SPECKLE - 0.5) * 0.4)[..., None], rgb(SPRUCE) * 0.6, color)
    warm = np.clip((-v * 0.9 + 0.25 + layers) * near * 2.6, 0, 1)
    warm = np.where(warm > SPECKLE * 0.75, np.clip(warm + 0.12, 0, 0.92), 0)[..., None]
    color = color * (1 - warm) + rgb(AMBER) * warm
    rim = ((np.abs(u) ** 2.7 + np.abs(v) ** 2.7) > 0.80) & (u < -0.25) & (v < 0.35)
    color = np.where((rim & (SPECKLE > 0.32))[..., None], rgb(TEAL) * 0.6 + rgb(MINT) * 0.4, color)
    if snow:
        line = -1 + snow * (1 + 0.45 * noise(W, 24, 3))[None, :] * np.clip(1.2 - np.abs(u) ** 3, 0, 1)
        white = (v < line)[..., None]
        color = np.where(white, np.where((near > 0.2 + SPECKLE * 0.45)[..., None], rgb("#FFD9A0"), rgb(IVORY)), color)
        color = np.where(((v >= line) & (v < line + 0.09))[..., None], rgb("#6E93A3"), color)
    outline = Image.new("L", (W * S, H * S))
    ImageDraw.Draw(outline).polygon(scaled(blob(cx, cy, rx + 3, ry + 3, wobble=0.02)), fill=255)
    o = np.asarray(shrink(outline), np.float32) / 255
    base = Image.fromarray(np.dstack([fill("#020D15"), o * 255]).astype(np.uint8), "RGBA")
    out.alpha_composite(base)
    out.alpha_composite(layer(color, m))


def lantern(out):
    x, y = LAMP
    ink, brass = "#07141C", "#1C3440"
    # The glow has no hard edge, and is part of this layer so it moves with the lamp.
    far = np.hypot(xx - x, yy - y)
    halo = np.clip(np.exp(-far / 74) * 0.95 - 0.03, 0, 1)
    halo = np.where(halo > SPECKLE * 0.42, halo, halo * 0.62)
    out.alpha_composite(Image.fromarray(np.dstack([fill(AMBER), halo * 225]).astype(np.uint8), "RGBA"))
    image, d = canvas()

    def box(x0, y0, x1, y1, color, r=0):
        d.rounded_rectangle([(x + x0) * S, (y + y0) * S, (x + x1) * S, (y + y1) * S], r * S, fill=color)

    d.arc([(x - 27) * S, (y - 96) * S, (x + 27) * S, (y - 30) * S], 180, 360, fill=ink, width=5 * S)
    d.polygon(scaled([(x - 11, y - 66), (x + 11, y - 66), (x + 36, y - 38), (x - 36, y - 38)]), fill=ink)
    d.polygon(scaled([(x - 8, y - 63), (x + 1, y - 63), (x + 5, y - 42), (x - 26, y - 42)]), fill=brass)
    box(-29, -40, 29, 40, ink, 3)
    box(-23, -34, 23, 34, "#F7B04E")
    d.ellipse([(x - 17) * S, (y - 22) * S, (x + 17) * S, (y + 32) * S], fill="#FFD488")
    d.polygon(scaled([(x, y - 19), (x + 9, y + 6), (x + 6, y + 20), (x, y + 25), (x - 6, y + 20), (x - 9, y + 6)]), fill="#FFF6E0")
    box(-7, 24, 7, 34, "#8A5320")
    for bar in (-23, 20):
        box(bar, -34, bar + 3, 34, ink)
    box(-36, 38, 36, 51, ink, 3)
    box(-33, 40, 8, 43, brass, 1)
    out.alpha_composite(shrink(image))


def cairn():
    out = Image.new("RGBA", (W, H))
    x = np.arange(W)

    # The ledge: dark rock with snow lying on its steps.
    top = np.interp(
        x,
        [0, 640, 860, 1000, 1090, 1190, 1270, 1370, 1600, 1690, 1790, 1860, W],
        [840, 822, 792, 760, 742, 706, 690, 668, 664, 686, 676, 700, 690],
    ) + 6 * noise(W, 60, 4)
    down = yy - top[None, :]
    crack = noise(W, 46, 4)
    left = np.clip(xx - down * 0.8, 0, W - 1).astype(int)
    face = crack[left] + 0.5 * (field(16) - 0.5)
    rock = np.where((face > 0.02)[..., None], rgb("#1D3946"), rgb("#0A1B26"))
    rock = np.where((face > 0.42)[..., None], rgb("#33586A"), rock)
    near = np.exp(-np.hypot((xx - LAMP[0]) * 0.8, yy - LAMP[1] - 200) / 190)
    snow = np.zeros((H, W), bool)
    lower = noise(W, 95, 3)
    for drop, thick in ((0, 25), (58, 15), (108, 11)):
        band = down - drop - (22 * lower if drop else 0)
        snow |= (band > -3) & (band < (thick * (1 + 0.8 * noise(W, 40, 4)))[None, :])
    color = np.where(snow[..., None], rgb(IVORY) * 0.94, rock)
    color = np.where((snow & (face < -0.12))[..., None], rgb("#7FA3B1"), color)
    color = np.where((snow & (near * 1.5 > 0.35 + SPECKLE * 0.7))[..., None], rgb("#FFCF8C"), color)
    out.alpha_composite(layer(color, down + 0.5))

    # Traces run through the snow from the cairn to small round nodes.
    lines, d = canvas()
    for points in (
        [(1400, 688), (1290, 716), (1215, 722), (1120, 768)],
        [(1430, 696), (1350, 742), (1290, 748), (1240, 782)],
        [(1540, 696), (1625, 736), (1700, 734), (1786, 772)],
        [(1560, 688), (1680, 706), (1745, 700), (1846, 728)],
    ):
        t = np.linspace(0, 1, 90)[:, None]
        p = [np.array(q, float) for q in points]
        curve = (1 - t) ** 3 * p[0] + 3 * (1 - t) ** 2 * t * p[1] + 3 * (1 - t) * t**2 * p[2] + t**3 * p[3]
        d.line(scaled(curve), fill=MINT, width=4 * S, joint="curve")
        ex, ey = points[-1]
        d.ellipse([(ex - 9) * S, (ey - 9) * S, (ex + 9) * S, (ey + 9) * S], fill=MINT)
    soft = lines.filter(ImageFilter.GaussianBlur(14))
    out.alpha_composite(shrink(soft))
    out.alpha_composite(shrink(lines))

    for args in (
        (CX - 104, 652, 88, 44, "#2E4C5A", 0.30),
        (CX + 98, 654, 96, 42, "#35505A", 0.26),
        (CX - 6, 594, 142, 38, "#3B5A68", 0.30),
        (CX - 44, 528, 82, 33, "#30505F", 0.0),
        (CX + 76, 532, 54, 29, "#43616C", 0.30),
        (CX + 8, 472, 106, 29, "#38596A", 0.22),
        (CX - 10, 416, 78, 29, "#46636D", 0.0),
        (CX + 10, 364, 64, 25, "#34566A", 0.0),
        (CX + 2, 314, 50, 26, "#48656F", 0.0),
    ):
        stone(out, *args)
    lantern(out)
    return out


def title(image, size=1.0):
    draw = ImageDraw.Draw(image)
    bold = "C:/Windows/Fonts/seguibl.ttf"
    y = 96
    for text, points, color in (("Beanie’s", 78, IVORY), ("Open Source", 108, IVORY), ("Contributions", 108, MINT)):
        draw.text((78, y), text, font=ImageFont.truetype(bold, points), fill=color)
        y += int(points * 1.08)
    small = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 31)
    draw.text((84, y + 30), "Every merged change adds a stone.", font=small, fill="#BFD1D9")
    return image


def main():
    images = ROOT / "docs" / "images"
    images.mkdir(parents=True, exist_ok=True)
    (ROOT / "assets").mkdir(exist_ok=True)
    back = peaks(
        [(0, 612), (190, 590), (330, 604), (520, 566), (640, 582), (800, 515), (890, 520), (1060, 340), (1150, 410), (1260, 350), (1400, 440), (1560, 395), (1700, 300), (1800, 370), (1880, 330), (W, 360)],
        30, 135, "#1C4152", IVORY, "#5C8A9C",
    )
    layers = {"sky": sky(), "range": back, "forest": forest(), "cairn": cairn()}
    flat = Image.new("RGBA", (W, H))
    for name, picture in layers.items():
        picture.save(images / f"{name}.webp", quality=86, method=6)
        flat.alpha_composite(picture.convert("RGBA"))
    flat = flat.convert("RGB")
    flat.save(ROOT / "assets" / "header-clean.webp", quality=90, method=6)
    named = title(flat.copy())
    named.save(ROOT / "assets" / "header.webp", quality=90, method=6)
    named.resize((1200, 500), Image.LANCZOS).save(images / "card.jpg", quality=88)


if __name__ == "__main__":
    main()
