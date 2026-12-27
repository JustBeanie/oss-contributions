"""Cuts the header into the layers the site scrolls at different speeds.

    python scripts/gen_banner.py

Reads assets/header-clean.webp, the artwork without its title. Writes the four layers
(sky, range, forest and cairn) and the picture for shared links to docs/images/, and
the README header with its title to assets/header.webp.

A layer keeps everything below its skyline, so one that sinks behind the next leaves
no gap. The lantern's glow is lifted out of the sky and moves with the lantern.

Needs Pillow and NumPy, which nothing else here does. The title uses Segoe UI from Windows.
"""

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
IMAGES = ROOT / "docs" / "images"
IVORY, MINT, AMBER = "#F7E8CC", "#5EF29A", (242, 160, 61)

# Traced on the 1942 x 809 artwork: x and y of each corner.
RANGE = """0 565 45 557 62 559 105 549 165 568 235 552 285 562 308 556 345 563 370 558 400 549 458 526
    520 539 570 515 620 492 645 495 680 480 730 463 755 449 770 440 820 405 870 383 900 366 935 347 965 357
    1000 372 1025 357 1052 338 1080 338 1110 322 1140 306 1170 288 1200 272 1235 285 1260 298 1295 312
    1565 265 1590 250 1620 232 1650 210 1670 195 1690 182 1720 195 1740 203 1765 189 1800 205 1860 220
    1880 232 1910 230 1942 225"""
FOREST = """0 572 90 582 160 601 260 601 300 591 380 580 450 595 490 604 610 580 640 571 660 562 700 560
    735 541 800 525 850 510 900 498 950 476 1000 449 1040 430 1075 417 1130 406 1180 384 1230 359 1270 345
    1595 420 1608 415 1625 377 1642 410 1650 392 1663 350 1678 388 1693 341 1708 362 1727 313 1746 362
    1766 311 1775 318 1791 267 1810 290 1833 207 1850 262 1866 258 1895 152 1916 215 1930 262 1938 236 1942 236"""
CAIRN = """0 649 95 646 130 637 170 628 205 636 240 647 265 644 300 636 335 632 370 640 398 647 420 637
    450 627 480 616 510 606 535 602 562 597 590 604 620 612 650 619 690 612 712 610 740 614 780 625 820 636
    848 645 870 646 900 637 950 632 980 625 1010 621 1060 628 1100 635 1115 634 1130 620 1147 603 1165 592
    1169 590 1171 550 1180 521 1200 495 1217 476 1237 457 1241 420 1250 392 1260 371 1275 353 1294 341
    1297 300 1302 275 1315 250 1336 240 1339 215 1350 185 1372 160 1395 150 1404 140 1407 90 1410 42 1425 18
    1445 8 1465 17 1478 38 1482 65 1486 135 1490 149 1520 165 1530 195 1533 225 1540 244 1560 260 1570 290
    1573 344 1582 351 1595 380 1598 425 1601 454 1620 474 1640 500 1651 530 1654 555 1660 557 1705 540
    1755 530 1805 537 1845 547 1865 551 1871 528 1887 489 1901 530 1915 545 1942 547"""
# Trees with sky or snow behind them: left, right, and the row from where they are solid.
WOODS = [(1602, 1702, 392), (1702, 1808, 355), (1808, 1942, 318)]
NOTCHES = [(1294, 200, 1350, 246), (1526, 200, 1566, 266), (1288, 290, 1318, 344), (1564, 290, 1600, 360), (1236, 400, 1270, 462), (1166, 540, 1186, 592)]
LAMP = (1445, 105)


def skyline(points, width):
    numbers = [int(n) for n in points.split()]
    return np.interp(np.arange(width), numbers[::2], numbers[1::2])


def below(line, height):
    """1 below the line and 0 above it, with a soft edge."""
    return np.clip(np.arange(height)[:, None] - line[None, :] + 0.5, 0, 1)


def picture(array):
    return Image.fromarray(np.clip(np.rint(array), 0, 255).astype(np.uint8))


def unlit(art):
    """Splits the lantern's glow from the sky behind it. The sky is blue, so whatever is redder is glow."""
    height, width = art.shape[:2]
    y, x = np.mgrid[0:height, 0:width]
    reach = np.clip((175 - np.hypot(x - LAMP[0], y - LAMP[1])) / 45, 0, 1)
    glow = np.clip((art[..., 0] - art[..., 2] + 30) / 215, 0, 0.9) * reach
    sky = (art - glow[..., None] * np.array(AMBER)) / (1 - glow[..., None])
    return np.clip(sky, 0, 255), glow


def main():
    art = np.asarray(Image.open(ROOT / "assets" / "header-clean.webp").convert("RGB")).astype(float)
    height, width = art.shape[:2]
    lines = {name: skyline(points, width) for name, points in (("range", RANGE), ("forest", FOREST), ("cairn", CAIRN))}
    sky, glow = unlit(art)
    masks = {name: below(line, height) for name, line in lines.items()}

    # Between branches, let the layer behind show.
    light = art.mean(-1)
    for left, right, solid in WOODS:
        rows = np.arange(solid)[:, None]
        dark = np.clip((58 - light[:solid, left:right]) / 18, 0, 1)
        dark = np.maximum(dark, np.clip((rows - solid + 16) / 16, 0, 1))
        masks["forest"][:solid, left:right] *= dark

    layers = {"sky": np.dstack([sky, np.full((height, width), 255.0)])}
    for name, mask in masks.items():
        layers[name] = np.dstack([art, mask * 255])

    # In the notches between the stones the sky shows, not the cairn.
    teal = (art[..., 1] - art[..., 0] > 30) & (art[..., 0] < 80)
    for left, top, right, bottom in NOTCHES:
        masks["cairn"][top:bottom, left:right][teal[top:bottom, left:right]] = 0

    # The glow goes behind the cairn, on its layer.
    solid = masks["cairn"]
    alpha = solid + glow * (1 - solid)
    color = (art * solid[..., None] + np.array(AMBER) * (glow * (1 - solid))[..., None]) / np.maximum(alpha, 1e-3)[..., None]
    layers["cairn"] = np.dstack([color, alpha * 255])

    # Nobody sees what the layers in front always cover. Made plain, the files are much smaller.
    names = list(layers)
    for i, name in enumerate(names[:-1]):
        front = np.min([lines[later] for later in names[i + 1 :]], axis=0)
        if name != "forest":  # the trees have gaps, so what's behind them has to stay
            front[1595:] = np.maximum(front[1595:], lines["cairn"][1595:] - 60)
        hidden = np.arange(height)[:, None] > front[None, :] + 10
        layers[name][..., :3][hidden] = (4, 24, 38)
    for name, layer in layers.items():
        image = picture(layer)
        (image.convert("RGB") if name == "sky" else image).save(IMAGES / f"{name}.webp", quality=86, method=6)

    named = picture(art)
    draw, y = ImageDraw.Draw(named), 86
    for text, size, tint in (("Beanie’s", 74, IVORY), ("Open Source", 102, IVORY), ("Contributions", 102, MINT)):
        draw.text((78, y), text, font=ImageFont.truetype("C:/Windows/Fonts/seguibl.ttf", size), fill=tint)
        y += int(size * 1.08)
    named.save(ROOT / "assets" / "header.webp", quality=90, method=6)
    named.resize((1200, 500), Image.LANCZOS).save(IMAGES / "card.jpg", quality=88)


if __name__ == "__main__":
    main()
