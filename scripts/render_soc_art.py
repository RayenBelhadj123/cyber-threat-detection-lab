"""Render Signal Room, an original procedural illustration for the SOC landing page.

Provenance: all geometry, lighting, and textures are generated below from a fixed
seed. No source photographs, borrowed assets, fonts, or network services are used.
Run: python scripts/render_soc_art.py (requires Pillow with WebP support).
"""

from hashlib import sha256
from math import exp
from pathlib import Path
from random import Random

from PIL import Image, ImageChops, ImageDraw, ImageFilter

WIDTH, HEIGHT = 2560, 1440
SIZE = WIDTH, HEIGHT
OUTPUT = Path(__file__).resolve().parents[1] / "frontend/public/art/signal-room.webp"
SEED = 463_917
VP_X, VP_Y, FOCAL = 0.74 * WIDTH, 0.475 * HEIGHT, 1550
NEAR, FAR = 1.25, 37.0
WALL, CEILING, FLOOR = 2.48, -2.04, 1.53


def project(point):
    x, y, z = point
    return round(VP_X + FOCAL * x / z), round(VP_Y + FOCAL * y / z)


def tint(rgb, gain):
    return tuple(min(255, round(c * gain)) for c in rgb)


def quad(draw, points, color):
    draw.polygon([project(p) for p in points], fill=color)


def line(draw, points, color, width=1):
    draw.line([project(p) for p in points], fill=color, width=width)


def side_panel(draw, x, top, bottom, z0, z1, color):
    quad(draw, [(x, top, z0), (x, top, z1), (x, bottom, z1), (x, bottom, z0)], color)


def horizontal(draw, y, x0, x1, z0, z1, color):
    quad(draw, [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], color)


def room(draw, rng):
    """Draw concrete, raised access flooring and overhead cable trays."""
    side_panel(draw, -WALL, CEILING, FLOOR, NEAR, FAR, (9, 17, 28))
    side_panel(draw, WALL, CEILING, FLOOR, NEAR, FAR, (11, 22, 32))
    horizontal(draw, CEILING, -WALL, WALL, NEAR, FAR, (12, 21, 31))
    horizontal(draw, FLOOR, -WALL, WALL, NEAR, FAR, (13, 23, 34))
    for i in range(23, 0, -1):
        z0, z1 = max(NEAR, i * 1.6), min(FAR, (i + 1) * 1.6)
        for k in range(-3, 3):
            x0, x1 = k * 0.82, (k + 1) * 0.82
            near_light = exp(-((z0 - 6.4) / 3.8) ** 2)
            gain = 0.81 + rng.random() * 0.24 + 0.27 * near_light * (1 - abs(x0) / 3)
            horizontal(draw, FLOOR, x0, x1, z0, z1, tint((15, 26, 37), gain))
            line(draw, [(x0, FLOOR, z0), (x1, FLOOR, z0)], (7, 13, 22))
            line(draw, [(x0, FLOOR, z0), (x0, FLOOR, z1)], (9, 16, 25))
        horizontal(draw, CEILING + 0.012, -WALL, WALL, z0, z0 + 0.06, (7, 14, 23))

    for sign in (-1, 1):
        for x, w, y, color in (
            (0.94, 0.075, -1.97, (23, 37, 50)),
            (1.08, 0.065, -1.95, (7, 13, 23)),
            (1.62, 0.22, -1.93, (9, 18, 28)),
            (1.83, 0.037, -1.925, (30, 46, 56)),
            (2.36, 0.12, -1.86, (20, 35, 46)),
        ):
            x0, x1 = sorted((sign * x, sign * (x + w)))
            horizontal(draw, y, x0, x1, NEAR, FAR, color)
        for y, color in ((1.45, (7, 12, 21)), (1.49, (24, 45, 58))):
            line(draw, [(sign * 2.39, y, NEAR), (sign * 2.39, y, FAR)], color, 2)


def end_bulkhead(draw, lights):
    z = FAR

    def face(x0, y0, x1, y1, color):
        quad(draw, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], color)

    face(-WALL, CEILING, WALL, FLOOR, (26, 44, 55))
    face(-1.20, -1.95, 1.20, FLOOR, (16, 29, 39))
    face(-0.96, -1.71, 0.96, FLOOR, (54, 82, 91))
    face(-0.87, -1.62, 0.87, FLOOR, (12, 28, 40))
    face(-0.72, -1.47, 0.72, 0.63, (27, 53, 66))
    face(-0.62, -1.38, 0.62, 0.53, (24, 47, 61))
    face(-0.022, -1.47, 0.022, FLOOR, (8, 19, 28))
    face(0.66, 0.25, 0.73, 0.59, (93, 115, 117))
    line(lights, [(-0.77, -1.76, z), (0.77, -1.76, z)], (91, 186, 207), 3)
    line(lights, [(1.06, -0.64, z), (1.06, -0.55, z)], (56, 176, 158), 2)


def racks(draw, lights, rng):
    """Build cabinet doors from projected server-unit faceplates and bevels."""
    spacing = 1.38
    for i in range(25, -1, -1):
        z0 = NEAR + spacing * i
        z1 = z0 + spacing - 0.045
        for side in (-1, 1):
            x = side * (WALL - rng.uniform(0.025, 0.14))
            spill = exp(-((z0 - 5.9) / 3.2) ** 2) + 0.45 * exp(-((z0 - 18) / 5) ** 2)
            strength = 0.80 + 0.22 * rng.random() + spill * (0.68 if side == 1 else 0.25)

            def panel(t, b, a, e, rgb):
                side_panel(draw, x, t, b, z0 + a, z1 - e, tint(rgb, strength))

            top, bottom = -1.88, 1.39
            quad(draw, [(x, top, z0), (side * 2.77, top, z0),
                        (side * 2.77, bottom, z0), (x, bottom, z0)],
                 tint((10, 18, 29), strength))
            panel(top, bottom, 0, 0, (19, 32, 44))
            panel(top + 0.08, bottom - 0.07, 0.085, 0.08, (5, 11, 19))
            panel(top + 0.03, top + 0.045, 0.016, 0.014, (50, 77, 89))
            panel(top + 0.09, bottom - 0.06, 0.021, spacing - 0.073, (54, 79, 90))
            panel(top + 0.10, bottom - 0.05, spacing - 0.102, 0.028, (32, 53, 66))
            panel(bottom - 0.084, bottom - 0.061, 0.065, 0.064, (46, 62, 75))
            for slot in range(19):
                y = -1.68 + 0.151 * slot
                h = rng.uniform(0.085, 0.129)
                metal = rng.choice(((16, 27, 41), (21, 34, 46), (29, 43, 54), (11, 19, 29)))
                panel(y, y + h, 0.12, 0.11, metal)
                panel(y, y + 0.012, 0.12, 0.11, (52, 68, 81))
                panel(y + h * 0.24, y + h * 0.83, 0.25, 0.35, (6, 13, 22))
                for vent in range(4 if z0 < 14 else 2):
                    yy = y + h * (0.28 + vent * 0.145)
                    panel(yy, yy + 0.007, 0.28, 0.39, (32, 48, 60))
                if rng.random() < 0.83:
                    for j in range(rng.choice((1, 2, 2, 3))):
                        depth = z0 + 0.15 + 0.032 * j
                        yy = y + h * 0.47
                        color = rng.choice(((37, 141, 198), (57, 195, 178), (75, 111, 202),
                                            (43, 133, 157), (27, 69, 102), (156, 116, 62)))
                        color = tint(color, (0.84 if side == -1 else 1.18) * rng.uniform(0.72, 1))
                        line(lights, [(x, yy, depth), (x, yy, depth + 0.018)], color,
                             max(1, round(14 / z0)))
                if slot in (5, 12) and i % 3 == 1:
                    panel(y + 0.035, y + 0.077, 0.46, 0.46, (48, 80, 90))
                    panel(y + 0.041, y + 0.071, 0.49, 0.49, (23, 47, 61))
            panel(-0.29, 0.20, 0.060, spacing - 0.151, (36, 51, 62))
            panel(-0.25, 0.16, 0.070, spacing - 0.150, (4, 10, 17))


def fixtures(draw, lights, reflections, rng):
    for z in (30.0, 22.2, 16.0, 11.2, 7.6, 5.2):
        housing = (-0.67, 0.96)
        horizontal(draw, -1.91, *housing, z, z + 0.26, (35, 52, 62))
        horizontal(draw, -1.897, -0.62, 0.91, z + 0.03, z + 0.22, (6, 11, 19))
        for a, b in ((-0.57, 0.14), (0.23, 0.86)):
            horizontal(lights, -1.887, a, b, z + 0.081, z + 0.135, (127, 207, 222))
            line(lights, [(a, -1.885, z + 0.112), (b, -1.885, z + 0.112)],
                 (195, 243, 246), max(1, round(10 / z)))
        # Treat the floor as brushed, semi-gloss tile, not a perfect mirror.
        for _ in range(100):
            x = rng.uniform(-0.68, 0.98)
            d = z * rng.uniform(0.75, 1.23)
            gain = rng.uniform(0.13, 0.59) * exp(-abs(d / z - 1) * 6)
            horizontal(reflections, FLOOR - 0.002, x, x + rng.uniform(0.012, 0.095), d,
                       d + rng.uniform(0.04, 0.4), tint((26, 104, 126), gain))
    for z in (4.65, 8.75, 14.3, 23.8):
        for y in (-1.8, 1.37):
            line(lights, [(WALL - 0.12, y, z), (WALL - 0.12, y, z + 0.43)],
                 (42, 139, 168), max(1, round(8 / z)))


def grade(scene, rng):
    """Composite a low-frequency haze field, vignette, and subtle sensor grain."""
    w, h = WIDTH // 4, HEIGHT // 4
    haze = bytearray()
    exposure = bytearray()
    for iy in range(h):
        y = iy / (h - 1)
        for ix in range(w):
            x = ix / (w - 1)
            ray = exp(-((x - 0.744 - 0.15 * (0.48 - y)) / 0.064) ** 2)
            deep = ray * exp(-((y - 0.48) / 0.24) ** 2)
            floor_mist = exp(-((x - 0.73) / 0.12) ** 2 - ((y - 0.61) / 0.14) ** 2)
            overhead = exp(-((x - 0.81) / 0.155) ** 2 - ((y - 0.23) / 0.23) ** 2)
            v = 0.15 + 0.73 * deep + 0.50 * floor_mist + 0.31 * overhead
            haze.extend((round(7 * v), round(22 * v), round(30 * v)))
            text_space = 0.34 + 0.66 * min(1.0, (x / 0.66) ** 2.2)
            edge = 1 - 0.28 * min(1, ((x - 0.69) / 0.88) ** 2 + ((y - 0.49) / 0.62) ** 2)
            exposure.append(round(255 * text_space * edge))
    haze_layer = Image.frombytes("RGB", (w, h), bytes(haze)).resize(SIZE, Image.Resampling.BICUBIC)
    vignette = Image.frombytes("L", (w, h), bytes(exposure)).resize(SIZE, Image.Resampling.BICUBIC)
    graded = ImageChops.multiply(ImageChops.screen(scene, haze_layer), vignette.convert("RGB"))
    texture = Image.frombytes("L", (WIDTH // 2, HEIGHT // 2), rng.randbytes(WIDTH * HEIGHT // 4))
    grain = texture.resize(SIZE, Image.Resampling.BILINEAR).point([round(v / 40) for v in range(256)])
    return ImageChops.add(graded, grain.convert("RGB"), offset=-3)


def render():
    rng = Random(SEED)
    scene = Image.new("RGB", SIZE, (8, 15, 25))
    emission = Image.new("RGB", SIZE)
    reflections = Image.new("RGB", SIZE)
    draw, lights = ImageDraw.Draw(scene), ImageDraw.Draw(emission)
    room(draw, rng)
    end_bulkhead(draw, lights)
    racks(draw, lights, rng)
    fixtures(draw, lights, ImageDraw.Draw(reflections), rng)
    # Stretch the soft reflections along the viewing direction.
    reflections = reflections.resize((WIDTH, HEIGHT // 4), Image.Resampling.BOX)
    reflections = reflections.filter(ImageFilter.GaussianBlur(4.5)).resize(SIZE, Image.Resampling.BICUBIC)
    scene = ImageChops.screen(scene, reflections)
    for radius, gain in ((4, 0.95), (15, 0.84), (45, 0.8)):
        glow = emission.filter(ImageFilter.GaussianBlur(radius)).point(
            [round(v * gain) for v in range(256)] * 3
        )
        scene = ImageChops.screen(scene, glow)
    scene = ImageChops.screen(scene, emission)
    return grade(scene, rng)


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    render().save(OUTPUT, format="WEBP", quality=84, method=6)
    with Image.open(OUTPUT) as image:
        image.load()
        if (image.format, image.mode, image.size) != ("WEBP", "RGB", SIZE):
            raise RuntimeError(f"Unexpected output: {image.format}, {image.mode}, {image.size}")
    data = OUTPUT.read_bytes()
    print(f"{OUTPUT.name}: {WIDTH}x{HEIGHT} RGB WebP, {len(data):,} bytes")
    print(f"SHA-256: {sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
