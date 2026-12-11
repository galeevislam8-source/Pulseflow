"""Генерация иконок PulseFlow для RuStore и Android launcher.

Рисует минималистичный белый огонёк с вырезом-пульсом на фоне #09090b.
Каждая плотность рендерится отдельно из векторного контура с суперсэмплингом,
поэтому линия пульса остаётся читаемой и на маленьких размерах.
"""

from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "android" / "app" / "src" / "main" / "res"
DIST = ROOT / "dist"

BACKGROUND = (9, 9, 11, 255)  # #09090b
WHITE = (255, 255, 255, 255)

# Контур огонька в локальной системе координат: x/y от 0 до 1.
FLAME_START = (0.50, 1.00)
FLAME_SEGMENTS = [
    ((0.22, 1.00), (0.12, 0.82), (0.16, 0.64)),
    ((0.19, 0.50), (0.32, 0.42), (0.36, 0.30)),
    ((0.39, 0.22), (0.43, 0.10), (0.50, 0.00)),
    ((0.57, 0.10), (0.61, 0.22), (0.64, 0.30)),
    ((0.68, 0.42), (0.81, 0.50), (0.84, 0.64)),
    ((0.88, 0.82), (0.78, 1.00), (0.50, 1.00)),
]

# Линия пульса (ЭКГ) внутри огонька, вырезается из белой заливки.
PULSE_POINTS = [
    (0.280, 0.600),
    (0.400, 0.600),
    (0.445, 0.665),
    (0.475, 0.430),
    (0.560, 0.775),
    (0.600, 0.600),
    (0.720, 0.600),
]


def cubic_points(p0, p1, p2, p3, steps=64):
    points = []
    for index in range(1, steps + 1):
        t = index / steps
        mt = 1.0 - t
        x = (
            mt**3 * p0[0]
            + 3 * mt**2 * t * p1[0]
            + 3 * mt * t**2 * p2[0]
            + t**3 * p3[0]
        )
        y = (
            mt**3 * p0[1]
            + 3 * mt**2 * t * p1[1]
            + 3 * mt * t**2 * p2[1]
            + t**3 * p3[1]
        )
        points.append((x, y))
    return points


def flame_polygon():
    points = [FLAME_START]
    current = FLAME_START
    for control1, control2, end in FLAME_SEGMENTS:
        points.extend(cubic_points(current, control1, control2, end))
        current = end
    return points


def scale_point(point, box):
    left, top, width, height = box
    return (left + point[0] * width, top + point[1] * height)


def render_mask(size, flame_height_ratio, pulse_width_ratio, min_pulse_px, supersample=4):
    """Возвращает L-маску с белым огоньком и вырезанным пульсом.

    Толщина линии = max(min_pulse_px, pulse_width_ratio * size) в пикселях
    итогового изображения, поэтому на малых плотностях линия не пропадает.
    """
    canvas = size * supersample
    mask = Image.new("L", (canvas, canvas), 0)
    draw = ImageDraw.Draw(mask)

    flame_height = canvas * flame_height_ratio
    flame_width = flame_height * 0.76
    box = (
        (canvas - flame_width) / 2,
        (canvas - flame_height) / 2,
        flame_width,
        flame_height,
    )

    polygon = [scale_point(point, box) for point in flame_polygon()]
    draw.polygon(polygon, fill=255)

    pulse = [scale_point(point, box) for point in PULSE_POINTS]
    width = max(min_pulse_px, pulse_width_ratio * size) * supersample
    draw.line(pulse, fill=0, width=int(round(width)), joint="curve")
    radius = width / 2
    for point in (pulse[0], pulse[-1]):
        draw.ellipse(
            (point[0] - radius, point[1] - radius, point[0] + radius, point[1] + radius),
            fill=0,
        )

    return mask.resize((size, size), Image.LANCZOS)


def compose_icon(size, mask, round_icon=False):
    if round_icon:
        icon = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        circle = Image.new("L", (size, size), 0)
        ImageDraw.Draw(circle).ellipse((0, 0, size - 1, size - 1), fill=255)
        icon.paste(Image.new("RGBA", (size, size), BACKGROUND), (0, 0), circle)
    else:
        icon = Image.new("RGBA", (size, size), BACKGROUND)

    icon.paste(WHITE, (0, 0), mask)
    return icon


def compose_foreground(size, mask):
    foreground = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    foreground.paste(WHITE, (0, 0), mask)
    return foreground


def main():
    DIST.mkdir(parents=True, exist_ok=True)

    regular_flame = 0.70
    regular_width = 0.026
    regular_min = 2.0

    # Иконка для RuStore.
    store_mask = render_mask(512, regular_flame, regular_width, regular_min)
    compose_icon(512, store_mask).save(DIST / "icon-512.png", optimize=True)

    densities = {
        "mdpi": 48,
        "hdpi": 72,
        "xhdpi": 96,
        "xxhdpi": 144,
        "xxxhdpi": 192,
    }

    for density, size in densities.items():
        folder = RES / f"mipmap-{density}"
        folder.mkdir(parents=True, exist_ok=True)

        regular = compose_icon(
            size, render_mask(size, regular_flame, regular_width, regular_min)
        )
        regular.save(folder / "ic_launcher.png", optimize=True)

        round_icon = compose_icon(
            size,
            render_mask(size, regular_flame, regular_width, regular_min),
            round_icon=True,
        )
        round_icon.save(folder / "ic_launcher_round.png", optimize=True)

        # Adaptive foreground: 108dp-слой, рисунок в safe zone (66.7%).
        fg_size = round(size * 108 / 48)
        foreground = compose_foreground(
            fg_size, render_mask(fg_size, 0.56, regular_width, regular_min)
        )
        foreground.save(folder / "ic_launcher_foreground.png", optimize=True)

    background_xml = RES / "values" / "ic_launcher_background.xml"
    background_xml.write_text(
        "<?xml version=\"1.0\" encoding=\"utf-8\"?>\n"
        "<resources>\n"
        "    <color name=\"ic_launcher_background\">#09090B</color>\n"
        "</resources>\n",
        encoding="utf-8",
    )

    print("Generated:")
    print(f"  {DIST / 'icon-512.png'}")
    for density in densities:
        print(f"  {RES / ('mipmap-' + density)}")
    print(f"  {background_xml}")


if __name__ == "__main__":
    main()
