"""
SIFI-REVOLUTION-85s
Builder: SIFI Revolution | Location: Biskra, Algeria
85 Frames @ 1280x720 — Cinematic PIL Drawing
Sections: Lunar Drilling | Regolith Processing | Geodesic Oasis | Celebration
"""

import os
import math
import random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

OUTPUT_DIR = r"C:\Users\F\Desktop\wahrane\frames"
os.makedirs(OUTPUT_DIR, exist_ok=True)

W, H = 1280, 720
TOTAL_FRAMES = 85

# ─── FONT HELPERS ──────────────────────────────────────────────────────────────
def get_font(size, bold=False):
    candidates = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/calibri.ttf",
    ]
    for path in candidates:
        try:
            return ImageFont.truetype(path, size)
        except:
            pass
    return ImageFont.load_default()

# ─── DRAWING UTILITIES ─────────────────────────────────────────────────────────
def draw_gradient_bg(img, color_top, color_bot):
    arr = np.zeros((H, W, 3), dtype=np.uint8)
    for c in range(3):
        col = np.linspace(color_top[c], color_bot[c], H, dtype=np.float32)
        arr[:, :, c] = col[:, None]
    return Image.fromarray(arr, 'RGB')

def make_gradient_img(top_rgb, bot_rgb):
    """Fast numpy gradient background, returns RGB Image"""
    arr = np.zeros((H, W, 3), dtype=np.uint8)
    for c in range(3):
        col = np.linspace(top_rgb[c], bot_rgb[c], H, dtype=np.float32)
        arr[:, :, c] = col[:, None]
    return Image.fromarray(arr, 'RGB')

def draw_stars(draw, count=120, seed=42):
    rng = random.Random(seed)
    for _ in range(count):
        x = rng.randint(0, W)
        y = rng.randint(0, H // 2)
        r = rng.randint(1, 3)
        alpha = rng.randint(160, 255)
        draw.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, alpha))

def draw_moon_surface(draw, y_base, color=(40, 40, 60), highlight=(80, 80, 100)):
    pts = []
    rng = random.Random(7)
    pts.append((0, H))
    for x in range(0, W + 60, 60):
        yv = y_base + rng.randint(-30, 30)
        pts.append((x, yv))
    pts.append((W, H))
    draw.polygon(pts, fill=color)
    # craters
    for cx, cy, cr in [(200, y_base - 10, 25), (900, y_base - 5, 18), (1100, y_base + 5, 12), (500, y_base + 8, 35)]:
        draw.ellipse([cx - cr, cy - cr // 3, cx + cr, cy + cr // 3], fill=(30, 30, 50), outline=(55, 55, 80))

def draw_bottom_bar(draw, h=52):
    draw.rectangle([0, H - h, W, H], fill=(0, 0, 0, 240))

def draw_yellow_text(draw, text, x, y, size=22, bold=True, shadow=True):
    font = get_font(size, bold)
    if shadow:
        draw.text((x + 2, y + 2), text, font=font, fill=(0, 0, 0, 180))
    draw.text((x, y), text, font=font, fill=(255, 220, 30))

def draw_cyan_text(draw, text, x, y, size=20, shadow=True):
    font = get_font(size, True)
    if shadow:
        draw.text((x + 2, y + 2), text, font=font, fill=(0, 0, 0, 180))
    draw.text((x, y), text, font=font, fill=(0, 230, 255))

def draw_white_text(draw, text, x, y, size=20):
    font = get_font(size, True)
    draw.text((x + 1, y + 1), text, font=font, fill=(0, 0, 0, 160))
    draw.text((x, y), text, font=font, fill=(255, 255, 255))

def draw_panel(draw, x, y, w, h, border=(0, 200, 255), alpha=160, label=""):
    draw.rectangle([x, y, x + w, y + h], fill=(5, 10, 25, alpha), outline=border, width=2)
    if label:
        draw.text((x + 8, y + 6), label, font=get_font(14, True), fill=border)

def vignette_overlay(img, strength=0.55):
    vimg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    vdraw = ImageDraw.Draw(vimg)
    steps = 60
    for i in range(steps):
        t = i / steps
        alpha = int(strength * 255 * t * t)
        margin = int(t * min(W, H) * 0.5)
        vdraw.rectangle([margin, margin, W - margin, H - margin],
                         outline=(0, 0, 0, alpha), width=4)
    img = Image.alpha_composite(img.convert("RGBA"), vimg)
    return img.convert("RGB")

def draw_scanlines(img, alpha=18):
    sl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sld = ImageDraw.Draw(sl)
    for y in range(0, H, 3):
        sld.line([(0, y), (W, y)], fill=(0, 0, 0, alpha))
    return Image.alpha_composite(img.convert("RGBA"), sl).convert("RGB")

# ─── SECTION 1: FRAMES 1–21 — Lunar South Pole Drilling ───────────────────────
def make_section1(frame_idx, global_idx):
    """Dark blue lunar drilling scene"""
    t = frame_idx / 20.0  # 0→1

    bg = make_gradient_img((0, 0, 15), (5, 8, 45))
    img = bg.convert("RGBA")
    draw = ImageDraw.Draw(img)

    # Stars
    rng = random.Random(99 + frame_idx)
    for _ in range(200):
        sx = rng.randint(0, W)
        sy = rng.randint(0, int(H * 0.55))
        sr = rng.randint(1, 2)
        sa = rng.randint(120, 255)
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(200, 220, 255, sa))

    # Earth in background (small crescent)
    ex, ey = 1150, 60
    draw.ellipse([ex - 38, ey - 38, ex + 38, ey + 38], fill=(30, 60, 120))
    draw.ellipse([ex - 32, ey - 36, ex + 32, ey + 36], fill=(50, 100, 180))
    draw.ellipse([ex - 20, ey - 25, ex + 20, ey + 25], fill=(40, 160, 80))
    # cloud wisps
    draw.ellipse([ex - 28, ey - 10, ex + 28, ey + 10], fill=(200, 210, 240, 100))

    # Moon surface
    surface_y = int(H * 0.62)
    pts = [(0, H)]
    rng2 = random.Random(5)
    for x in range(0, W + 80, 80):
        yv = surface_y + rng2.randint(-25, 25)
        pts.append((x, yv))
    pts.append((W, H))
    draw.polygon(pts, fill=(18, 20, 38))
    # surface texture
    for cx, cr in [(150, 22), (400, 15), (750, 30), (1050, 18), (1200, 12)]:
        cy = surface_y + rng2.randint(-5, 10)
        draw.ellipse([cx - cr, cy - cr // 3, cx + cr, cy + cr // 3],
                      fill=(12, 14, 28), outline=(30, 32, 55))

    # Ice/frost patches on surface
    frost_alpha = int(60 + 100 * t)
    for fx, fy, fr in [(300, surface_y - 5, 40), (600, surface_y + 10, 55),
                        (850, surface_y - 8, 35), (1000, surface_y + 5, 28)]:
        draw.ellipse([fx - fr, fy - fr // 2, fx + fr, fy + fr // 2],
                      fill=(150, 180, 220, frost_alpha))

    # LN2 vapor plume (animated)
    for vi in range(8):
        vx = 620 + rng.randint(-15, 15)
        vy_base = surface_y - 20
        vapor_h = int(60 + 80 * t + rng.randint(-10, 20))
        for vly in range(0, vapor_h, 6):
            spread = int(vly * 0.6)
            va = max(0, int(180 - vly * 2.0))
            blue_shift = min(255, 200 + vly)
            draw.ellipse([vx - spread, vy_base - vly - 6,
                           vx + spread, vy_base - vly + 6],
                          fill=(150, 200, blue_shift, va))

    # Additional cryo vapor wisps
    for wi in range(5):
        wx = 550 + wi * 30 + rng.randint(-10, 10)
        wy = surface_y - rng.randint(10, 50)
        draw.ellipse([wx - 20, wy - 8, wx + 20, wy + 8],
                      fill=(180, 210, 255, rng.randint(40, 90)))

    # Drill assembly — central mechanical structure
    drill_x = 630
    drill_top = int(H * 0.12)
    drill_bot = surface_y + 10 + int(10 * t)  # drilling down

    # Main drill body (dark metal)
    draw.rectangle([drill_x - 22, drill_top, drill_x + 22, drill_bot - 60],
                    fill=(35, 38, 48), outline=(80, 90, 110), width=2)
    # Gold/brass highlights on body
    for hy in range(drill_top + 10, drill_bot - 80, 25):
        draw.rectangle([drill_x - 22, hy, drill_x + 22, hy + 8],
                        fill=(120, 90, 20))
        draw.rectangle([drill_x - 20, hy + 2, drill_x + 20, hy + 5],
                        fill=(200, 150, 30))

    # NASA logos on body
    draw.rectangle([drill_x - 20, drill_top + 15, drill_x + 20, drill_top + 35],
                    fill=(10, 10, 10), outline=(0, 150, 255))
    draw.text((drill_x - 16, drill_top + 18), "NASA", font=get_font(14, True), fill=(255, 255, 255))

    # Drill bit (rotating indication via color)
    bit_top = drill_bot - 60
    bit_bot = drill_bot + int(10 * t)
    draw.polygon([(drill_x - 18, bit_top), (drill_x + 18, bit_top),
                   (drill_x + 8, bit_top + 30), (drill_x, bit_bot), (drill_x - 8, bit_top + 30)],
                  fill=(60, 70, 80))
    # flutes
    for fi in range(4):
        fy = bit_top + fi * 10
        draw.line([(drill_x - 15, fy), (drill_x + 15, fy + 8)],
                   fill=(150, 160, 180), width=2)

    # Support arms
    draw.line([(drill_x - 22, drill_top + 50), (drill_x - 80, drill_top + 100)],
               fill=(60, 70, 90), width=5)
    draw.line([(drill_x + 22, drill_top + 50), (drill_x + 80, drill_top + 100)],
               fill=(60, 70, 90), width=5)

    # Cold trap box (right side)
    ct_x, ct_y = 830, int(H * 0.3)
    draw.rectangle([ct_x, ct_y, ct_x + 160, ct_y + 100],
                    fill=(10, 15, 35), outline=(0, 180, 255), width=2)
    draw.text((ct_x + 8, ct_y + 6), "COLD TRAP", font=get_font(13, True), fill=(0, 200, 255))
    draw.text((ct_x + 8, ct_y + 24), "STATUS: ACTIVE", font=get_font(11), fill=(0, 255, 100))
    draw.text((ct_x + 8, ct_y + 40), f"TEMP: -{int(196 - 5 * t):.0f}°C", font=get_font(11), fill=(150, 200, 255))
    draw.text((ct_x + 8, ct_y + 56), "LN2 FLOW: OK", font=get_font(11), fill=(150, 200, 255))
    draw.text((ct_x + 8, ct_y + 72), "EFFICIENCY: 99.4%", font=get_font(11), fill=(0, 255, 180))

    # H2O reaction panel (left side)
    rx, ry = 80, int(H * 0.3)
    draw.rectangle([rx, ry, rx + 190, ry + 110],
                    fill=(5, 10, 20, 200), outline=(0, 150, 255), width=2)
    draw.text((rx + 8, ry + 6), "ELECTROLYSIS UNIT", font=get_font(12, True), fill=(0, 200, 255))
    draw.text((rx + 8, ry + 26), "H₂O  →  H₂ + O₂", font=get_font(14, True), fill=(255, 255, 100))
    draw.text((rx + 8, ry + 50), f"OUTPUT H₂: {int(t * 2.4 * 10) / 10:.1f} L/hr", font=get_font(11), fill=(150, 220, 255))
    draw.text((rx + 8, ry + 66), f"OUTPUT O₂: {int(t * 1.2 * 10) / 10:.1f} L/hr", font=get_font(11), fill=(150, 220, 255))
    draw.text((rx + 8, ry + 82), "CRYOGENIC SPLIT", font=get_font(11), fill=(0, 255, 180))

    # Depth indicator
    depth_cm = int(t * 10)
    draw.text((drill_x + 30, drill_top + 60),
               f"DEPTH: {depth_cm}cm", font=get_font(13, True), fill=(255, 200, 0))

    # Bottom bar
    draw.rectangle([0, H - 52, W, H], fill=(0, 0, 0))
    draw_yellow_text(draw,
        f"FRAME {global_idx:02d}/85  •  SIFI-REVOLUTION-85s  •  BISKRA SPACE RESEARCH  •  "
        f"-230°C AMBIENT  |  DRILL DEPTH: {depth_cm}cm  |  LN₂ VAPOR: -196°C  |  COLD TRAP: ACTIVE",
        10, H - 44, size=16)

    # Top overlay text
    draw_yellow_text(draw, f"-230°C AMBIENT  •  LN₂ VAPOR: -196°C  •  COLD TRAP ACTIVE", 10, 10, size=20)
    draw_cyan_text(draw, f"REACTION: H₂O → H₂ + O₂  |  ELECTROLYSIS / CRYOGENIC SPLIT PROCESS", 10, 38, size=16)

    img = vignette_overlay(img)
    img = draw_scanlines(img)
    return img


# ─── SECTION 2: FRAMES 22–42 — Regolith Conveyor & Graphene Synthesis ─────────
def make_section2(frame_idx, global_idx):
    """Industrial lunar factory — conveyor bags, ultrasonic, graphene"""
    t = frame_idx / 20.0
    bag_num = max(1, min(96, int(frame_idx / 20.0 * 96) + 1))

    img = make_gradient_img((2, 5, 10), (12, 17, 30))
    draw = ImageDraw.Draw(img)

    # Moon visible through viewport (upper right)
    draw.ellipse([1050, 20, 1250, 160], fill=(180, 185, 195), outline=(200, 205, 215))
    draw.ellipse([1060, 30, 1240, 150], fill=(160, 165, 175))
    # moon craters
    for mc in [(1120, 70, 15), (1180, 100, 10), (1140, 120, 8)]:
        draw.ellipse([mc[0]-mc[2], mc[1]-mc[2]//2, mc[0]+mc[2], mc[1]+mc[2]//2],
                      fill=(140, 145, 155), outline=(120, 125, 135))

    # Stars
    rng = random.Random(42 + frame_idx)
    for _ in range(80):
        sx, sy = rng.randint(0, 1040), rng.randint(0, 180)
        draw.ellipse([sx-1, sy-1, sx+1, sy+1], fill=(200, 210, 230))

    # Factory floor
    floor_y = int(H * 0.72)
    draw.rectangle([0, floor_y, W, H], fill=(20, 22, 28))
    # floor grid lines
    for gx in range(0, W, 80):
        draw.line([(gx, floor_y), (gx, H)], fill=(30, 35, 45), width=1)

    # ── Conveyor belt ──
    belt_y1, belt_y2 = int(H * 0.58), int(H * 0.72)
    conveyor_offset = int(t * 80) % 40
    draw.rectangle([0, belt_y1 + 15, W, belt_y2], fill=(35, 38, 42))
    # belt segments
    for bx in range(-40 + conveyor_offset, W + 40, 40):
        draw.line([(bx, belt_y1 + 15), (bx - 20, belt_y2)], fill=(55, 60, 68), width=2)
    draw.rectangle([0, belt_y1 + 12, W, belt_y1 + 18], fill=(80, 85, 90))
    draw.rectangle([0, belt_y2 - 3, W, belt_y2 + 3], fill=(80, 85, 90))

    # ── Regolith bags on belt ──
    bag_positions = []
    for bi in range(8):
        bx = int(bi * 155 - (t * 155 * 0.6) % 155 + 40)
        bag_positions.append(bx)

    for bi, bx in enumerate(bag_positions):
        actual_bag = (bag_num - 4 + bi) % 96 + 1
        if actual_bag < 1: actual_bag = 1
        by = belt_y1 + 5

        # Bag body
        draw.rectangle([bx, by, bx + 120, by + 55], fill=(55, 60, 70), outline=(80, 90, 100), width=2)
        # Bag stitching
        draw.rectangle([bx + 4, by + 4, bx + 116, by + 51], fill=None, outline=(70, 75, 85))
        # Bag text
        draw.text((bx + 6, by + 6), "LUNAR REGOLITH", font=get_font(9, True), fill=(180, 190, 200))
        draw.text((bx + 6, by + 20), f"BAG {actual_bag:02d}/96", font=get_font(13, True), fill=(255, 220, 30))
        draw.text((bx + 6, by + 36), "COLLECTED: LZ-7", font=get_font(9), fill=(150, 160, 170))

        # Weight label
        draw.rectangle([bx + 70, by + 32, bx + 118, by + 52], fill=(30, 35, 45))
        draw.text((bx + 72, by + 34), f"{rng.randint(18, 23)}kg", font=get_font(11, True), fill=(0, 220, 160))

    # ── Ultrasonic unit panel (left) ──
    us_x, us_y = 30, 80
    draw.rectangle([us_x, us_y, us_x + 230, us_y + 160],
                    fill=(5, 12, 25), outline=(0, 200, 255), width=2)
    draw.text((us_x + 8, us_y + 8), "ULTRASONIC 40kHz", font=get_font(14, True), fill=(0, 220, 255))
    draw.text((us_x + 8, us_y + 30), "CRACKING UNIT", font=get_font(13, True), fill=(0, 200, 200))
    draw.text((us_x + 8, us_y + 52), "ACTIVE", font=get_font(12, True), fill=(0, 255, 100))
    draw.text((us_x + 8, us_y + 70), "Frequency: 40kHz", font=get_font(11), fill=(150, 220, 255))
    draw.text((us_x + 8, us_y + 86), "Power: 3.2kW", font=get_font(11), fill=(150, 220, 255))
    draw.text((us_x + 8, us_y + 102), "Mode: CRACKING", font=get_font(11), fill=(150, 220, 255))
    draw.text((us_x + 8, us_y + 118), f"Particle Size: {5 - int(t*3)}-{8 - int(t*3)}μm", font=get_font(11), fill=(0, 255, 180))

    # Ultrasonic wave visualization
    for wi in range(5):
        wy = us_y + 145 + wi * 3
        amp = 4
        pts = []
        for wx in range(us_x + 8, us_x + 222, 4):
            wvy = int(wy + amp * math.sin((wx + frame_idx * 15) * 0.3))
            pts.append((wx, wvy))
        if len(pts) > 1:
            draw.line(pts, fill=(0, 180, 255, 180), width=1)

    # Physical ultrasonic emitter above belt
    emitter_x = 220
    draw.rectangle([emitter_x, belt_y1 - 60, emitter_x + 80, belt_y1 - 5],
                    fill=(40, 45, 55), outline=(0, 180, 255))
    draw.text((emitter_x + 5, belt_y1 - 50), "40kHz", font=get_font(12, True), fill=(0, 220, 255))
    # sonic beams
    for beam_i in range(5):
        bx2 = emitter_x + 10 + beam_i * 15
        alpha_b = 200 - beam_i * 20
        draw.line([(bx2, belt_y1 - 5), (bx2, belt_y1 + 15)],
                   fill=(0, 180, 255), width=2)

    # ── N2+CO2 Reactor central panel ──
    r2x, r2y = 500, 60
    draw.rectangle([r2x, r2y, r2x + 280, r2y + 190],
                    fill=(5, 10, 20), outline=(0, 180, 255), width=2)
    draw.text((r2x + 8, r2y + 8), "N₂+CO₂ CONVERSION", font=get_font(14, True), fill=(0, 220, 255))
    draw.text((r2x + 8, r2y + 28), "REACTOR — GRAPHENE", font=get_font(13, True), fill=(0, 200, 200))
    draw.text((r2x + 8, r2y + 48), "SYNTHESIS", font=get_font(13, True), fill=(0, 200, 200))
    draw.text((r2x + 8, r2y + 70), "Gas Input: N₂ + CO₂", font=get_font(11), fill=(150, 220, 255))
    efficiency = min(98.7, 70 + t * 28.7)
    draw.text((r2x + 8, r2y + 86), f"Conversion: {efficiency:.1f}% efficiency", font=get_font(11), fill=(0, 255, 180))
    draw.text((r2x + 8, r2y + 102), "Output: Graphene Layer", font=get_font(11), fill=(255, 220, 30))
    draw.text((r2x + 8, r2y + 118), "STATUS: SYNTHESIS COMPLETE", font=get_font(11), fill=(0, 255, 100))

    # Hexagon graphene lattice visualization in reactor
    hex_cx, hex_cy = r2x + 190, r2y + 100
    hex_size = 14
    for hrow in range(-2, 3):
        for hcol in range(-2, 3):
            hx = hex_cx + hcol * hex_size * 1.73
            hy = hex_cy + hrow * hex_size * 2 + (hcol % 2) * hex_size
            pts_h = []
            for angle in range(0, 360, 60):
                rad = math.radians(angle + frame_idx * 2)
                pts_h.append((hx + hex_size * 0.9 * math.cos(rad),
                               hy + hex_size * 0.9 * math.sin(rad)))
            draw.polygon(pts_h, outline=(0, 220, 255), fill=(0, 30, 50))

    # ── Graphene output panel (right) ──
    gx, gy = 950, 60
    draw.rectangle([gx, gy, gx + 200, gy + 160],
                    fill=(10, 15, 30), outline=(0, 180, 255), width=2)
    draw.text((gx + 8, gy + 8), "GRAPHENE SHEET", font=get_font(14, True), fill=(255, 220, 30))
    draw.text((gx + 8, gy + 28), "Tensile: 200x Steel", font=get_font(11), fill=(150, 220, 255))
    draw.text((gx + 8, gy + 44), "Conductivity: 1.5×10⁶", font=get_font(10), fill=(150, 220, 255))
    layers_done = int(t * 48)
    draw.text((gx + 8, gy + 60), f"Layers built: {layers_done}/48", font=get_font(11), fill=(0, 255, 180))
    draw.text((gx + 8, gy + 76), "STATUS:", font=get_font(11, True), fill=(0, 255, 100))
    draw.text((gx + 8, gy + 92), "SYNTHESIS COMPLETE", font=get_font(11), fill=(0, 255, 100))

    # Graphene sheet animation (layered lines)
    for li in range(min(layers_done, 20)):
        lx1 = gx + 8 + li * 2
        lx2 = gx + 190 - li * 2
        ly = gy + 115 + li * 2
        alpha_l = 180 - li * 4
        col = (0, min(255, 100 + li * 8), min(255, 180 + li * 4))
        draw.line([(lx1, ly), (lx2, ly)], fill=col, width=1)

    # Bag counter overlay
    draw.rectangle([0, floor_y - 35, 300, floor_y - 5], fill=(0, 0, 0, 180))
    draw.text((10, floor_y - 30),
               f"CONVEYOR: BAG {bag_num:02d}/96  |  PROCESSED: {int(t*96):02d}",
               font=get_font(14, True), fill=(255, 220, 30))

    # Bottom bar
    draw.rectangle([0, H - 52, W, H], fill=(0, 0, 0))
    draw_yellow_text(draw,
        f"FRAME {global_idx:02d}/85  •  SIFI-REVOLUTION-85s  •  "
        f"REGOLITH BAG {bag_num:02d}/96  |  ULTRASONIC 40kHz 3.2kW  |  "
        f"N₂+CO₂ → GRAPHENE  |  STRENGTH: 200x STEEL",
        10, H - 44, size=16)

    # Top overlay
    draw_yellow_text(draw, "LUNAR REGOLITH PROCESSING  •  GRAPHENE SYNTHESIS", 10, 10, size=20)
    draw_cyan_text(draw, f"BAG {bag_num:02d}/96  |  ULTRASONIC CRACKING 40kHz 3.2kW  |  N₂+CO₂ REACTOR  |  EFFICIENCY: {efficiency:.1f}%", 10, 38, size=16)

    img = vignette_overlay(img)
    img = draw_scanlines(img)
    return img


# ─── SECTION 3: FRAMES 43–63 — Golden Geodesic Dome / Lunar Oasis ─────────────
def make_section3(frame_idx, global_idx):
    """Golden geodesic dome exterior + interior oasis"""
    t = frame_idx / 20.0

    img = make_gradient_img((10, 9, 23), (2, 3, 8))
    draw = ImageDraw.Draw(img)

    # Stars (dense)
    rng = random.Random(123 + frame_idx)
    for _ in range(300):
        sx = rng.randint(0, W)
        sy = rng.randint(0, int(H * 0.5))
        sa = rng.randint(100, 255)
        draw.ellipse([sx-1, sy-1, sx+1, sy+1], fill=(200, 210, 240, sa))

    # Milky way band
    for _ in range(150):
        mx = rng.randint(0, W)
        my = rng.randint(int(H*0.05), int(H*0.35))
        draw.ellipse([mx-1, my-1, mx+1, my+1], fill=(180, 185, 210, rng.randint(40, 100)))

    # Earth (prominent upper left)
    ex, ey, er = 180, 80, 70
    draw.ellipse([ex-er, ey-er, ex+er, ey+er], fill=(30, 50, 100))
    draw.ellipse([ex-er+5, ey-er+5, ex+er-5, ey+er-5], fill=(40, 100, 180))
    # continents
    draw.ellipse([ex-30, ey-20, ex+10, ey+30], fill=(40, 150, 70))
    draw.ellipse([ex+5, ey-30, ex+45, ey+10], fill=(40, 150, 70))
    draw.ellipse([ex-50, ey+10, ex-10, ey+40], fill=(40, 150, 70))
    # clouds
    draw.ellipse([ex-40, ey-30, ex+20, ey-10], fill=(220, 225, 240, 150))
    draw.ellipse([ex-10, ey+20, ex+50, ey+40], fill=(220, 225, 240, 120))
    # atmosphere glow
    for gi in range(5):
        gr = er + gi * 3
        ga = 20 - gi * 3
        draw.ellipse([ex-gr, ey-gr, ex+gr, ey+gr], outline=(80, 120, 255, ga), width=2)

    # Moon surface (barren, gray)
    surface_y = int(H * 0.6)
    s_pts = [(0, H)]
    rng2 = random.Random(13)
    for x in range(0, W + 100, 100):
        yv = surface_y + rng2.randint(-20, 20)
        s_pts.append((x, yv))
    s_pts.append((W, H))
    draw.polygon(s_pts, fill=(40, 42, 50))
    # rocks
    for rx2, ry2, rr2 in [(100, surface_y+5, 18), (350, surface_y-5, 12),
                            (900, surface_y+8, 22), (1150, surface_y+2, 15)]:
        draw.ellipse([rx2-rr2, ry2-rr2//2, rx2+rr2, ry2+rr2//2],
                      fill=(50, 52, 62), outline=(60, 62, 75))

    # ── GEODESIC DOME (main subject) ──
    dome_cx = W // 2
    dome_cy = surface_y + 20  # sits on surface
    dome_rx = 340
    dome_ry = 280

    # Dome interior glow (green lush atmosphere)
    for gi2 in range(8):
        gfx = dome_cx - dome_rx + gi2 * 10
        gfy = dome_cy - dome_ry + gi2 * 10
        gfw = dome_rx * 2 - gi2 * 20
        gfh = dome_ry - gi2 * 10
        alpha_dome = int(60 - gi2 * 7)
        draw.ellipse([gfx, gfy, gfx + gfw, gfy + gfh],
                      fill=(20, int(60 + t * 40), 30, alpha_dome))

    # Palm trees inside dome
    palm_positions = [(dome_cx - 180, dome_cy + 20), (dome_cx - 60, dome_cy + 10),
                       (dome_cx + 100, dome_cy + 15), (dome_cx + 220, dome_cy + 25)]
    for px2, py2 in palm_positions:
        trunk_h = rng.randint(70, 100)
        # trunk
        draw.line([(px2, py2), (px2 + rng.randint(-10, 10), py2 - trunk_h)],
                   fill=(80, 55, 20), width=6)
        # fronds
        for fi2 in range(6):
            ang = math.radians(fi2 * 60 + rng.randint(-15, 15))
            fx2 = px2 + rng.randint(-10, 10)
            fy2 = py2 - trunk_h
            ex2 = fx2 + int(50 * math.cos(ang))
            ey2 = fy2 + int(30 * math.sin(ang)) - 20
            draw.line([(fx2, fy2), (ex2, ey2)], fill=(30, 150, 40), width=3)
            # frond sub-leaves
            for sfi in range(5):
                sx2 = fx2 + int((ex2 - fx2) * sfi / 5)
                sy2 = fy2 + int((ey2 - fy2) * sfi / 5)
                draw.line([(sx2, sy2), (sx2 + 12, sy2 - 10)], fill=(40, 170, 50), width=2)

    # Bioluminescent mushrooms
    mush_positions = [(dome_cx - 220, dome_cy + 30), (dome_cx - 140, dome_cy + 35),
                       (dome_cx + 150, dome_cy + 32), (dome_cx + 250, dome_cy + 28),
                       (dome_cx - 10, dome_cy + 40)]
    mush_colors = [(0, 200, 255), (100, 50, 255), (0, 255, 180), (255, 100, 200), (50, 255, 100)]
    for (mx2, my2), mc2 in zip(mush_positions, mush_colors):
        # stem
        draw.rectangle([mx2-4, my2, mx2+4, my2+25], fill=(180, 180, 200))
        # cap
        draw.ellipse([mx2-15, my2-12, mx2+15, my2+8], fill=mc2)
        # glow halo
        for gi3 in range(4):
            gr3 = 15 + gi3 * 6
            ga3 = int((30 - gi3 * 6) * (0.5 + 0.5 * math.sin(frame_idx * 0.4 + mx2)))
            draw.ellipse([mx2-gr3, my2-gr3+5, mx2+gr3, my2+gr3-5],
                          outline=mc2, width=1)

    # Ground cover (green lush)
    for gci in range(0, W, 15):
        gcx = gci + rng.randint(-3, 3)
        gcy = dome_cy + rng.randint(20, 45)
        draw.ellipse([gcx-6, gcy-4, gcx+6, gcy+4], fill=(20, 120, 30))

    # Small water pool
    draw.ellipse([dome_cx - 60, dome_cy + 28, dome_cx + 60, dome_cy + 50],
                  fill=(20, 80, 140), outline=(30, 120, 200))
    # water shimmer
    for wi2 in range(3):
        wx2 = dome_cx - 40 + wi2 * 30 + int(5 * math.sin(frame_idx * 0.5 + wi2))
        draw.ellipse([wx2-8, dome_cy+34, wx2+8, dome_cy+38], fill=(80, 160, 220, 120))

    # ── Geodesic dome structure (gold triangular grid) ──
    # Draw dome outline + triangular grid
    dome_pts = []
    n_pts = 32
    for i in range(n_pts + 1):
        ang = math.pi * i / n_pts
        dx = dome_cx + int(dome_rx * math.cos(math.pi - ang))
        dy = dome_cy - int(dome_ry * math.sin(ang))
        dome_pts.append((dx, dy))
    dome_pts.append((dome_cx + dome_rx, dome_cy))
    dome_pts.append((dome_cx - dome_rx, dome_cy))

    # Fill dome (semi-transparent)
    draw.ellipse([dome_cx - dome_rx, dome_cy - dome_ry,
                   dome_cx + dome_rx, dome_cy + 10],
                  fill=(30, 60, 50, 80), outline=(200, 160, 20), width=3)

    # Geodesic grid lines (gold)
    for row in range(1, 7):
        ang_row = math.pi * row / 7
        y_grid = dome_cy - int(dome_ry * math.sin(ang_row))
        half_w = abs(int(dome_rx * math.cos(math.pi / 2 - ang_row + math.pi / 2)))
        if half_w < 4:
            continue  # skip degenerate arc
        # horizontal ring
        draw.arc([dome_cx - half_w, y_grid - 8, dome_cx + half_w, y_grid + 8],
                  0, 180, fill=(200, 160, 20, 160), width=2)

    # Vertical geodesic lines
    for col in range(-3, 4):
        ang_col = col * math.pi / 7
        x1 = dome_cx + int(dome_rx * math.sin(ang_col))
        draw.line([(x1, dome_cy), (dome_cx, dome_cy - dome_ry)],
                   fill=(180, 140, 15, 120), width=2)

    # Dome border (thick gold outline — upper half ellipse)
    draw.arc([dome_cx - dome_rx, dome_cy - dome_ry,
               dome_cx + dome_rx, dome_cy],
              180, 360, fill=(220, 175, 25), width=4)
    draw.line([(dome_cx - dome_rx, dome_cy), (dome_cx + dome_rx, dome_cy)],
               fill=(220, 175, 25), width=4)

    # HUD panel inside dome
    hud_x, hud_y = dome_cx - 80, dome_cy - 50
    draw.rectangle([hud_x, hud_y, hud_x + 160, hud_y + 60],
                    fill=(5, 10, 20, 180), outline=(0, 220, 255), width=2)
    draw.text((hud_x + 6, hud_y + 5), "O₂: 21.0%  |  14.7 PSI", font=get_font(12, True), fill=(0, 255, 180))
    draw.text((hud_x + 6, hud_y + 22), "NOMINAL", font=get_font(14, True), fill=(0, 255, 100))
    draw.text((hud_x + 6, hud_y + 40), "ATMOSPHERE: ACTIVE", font=get_font(10), fill=(150, 220, 255))

    # Bottom bar
    draw.rectangle([0, H - 52, W, H], fill=(0, 0, 0))
    draw_yellow_text(draw,
        f"FRAME {global_idx:02d}/85  •  SIFI-REVOLUTION-85s  •  "
        f"GEODESIC OASIS DOME  |  O₂: 21.0%  |  14.7 PSI  |  EARTH IN SKY",
        10, H - 44, size=16)

    # Top overlay
    draw_yellow_text(draw, "GOLDEN GEODESIC DOME  •  LUNAR OASIS", 10, 10, size=22)
    draw_cyan_text(draw, "O₂: 21.0%  |  14.7 PSI NOMINAL  |  BIOLUMINESCENT BIOSPHERE  |  PALM TREES ACTIVE", 10, 40, size=16)

    img = vignette_overlay(img)
    img = draw_scanlines(img)
    return img


# ─── SECTION 4: FRAMES 64–85 — Celebration Inside Dome ───────────────────────
def make_section4(frame_idx, global_idx):
    """Interior celebration — astronaut, Algerian flag, Dattes, Goat Milk, MISSION 96"""
    t = frame_idx / 21.0

    img = make_gradient_img((10, 20, 10), (30, 55, 25))
    draw = ImageDraw.Draw(img)

    # Dome ceiling suggestion (curved arc)
    draw.arc([W//2 - 450, -200, W//2 + 450, 350], 0, 180, fill=(180, 140, 20, 100), width=4)
    draw.arc([W//2 - 350, -180, W//2 + 350, 300], 10, 170, fill=(150, 120, 15, 60), width=3)

    # Stars visible through dome panels (upper corners)
    rng = random.Random(77 + frame_idx)
    for _ in range(40):
        sx = rng.choice([rng.randint(0, 150), rng.randint(1130, W)])
        sy = rng.randint(0, 180)
        draw.ellipse([sx-1, sy-1, sx+1, sy+1], fill=(200, 210, 240))

    # Earth through dome upper-right
    ex3, ey3 = 1180, 70
    draw.ellipse([ex3-45, ey3-45, ex3+45, ey3+45], fill=(30, 60, 110))
    draw.ellipse([ex3-40, ey3-40, ex3+40, ey3+40], fill=(40, 100, 175))
    draw.ellipse([ex3-25, ey3-15, ex3+15, ey3+25], fill=(40, 150, 70))
    draw.ellipse([ex3-10, ey3-30, ex3+30, ey3+5], fill=(40, 150, 70))

    # Floor
    floor_y = int(H * 0.78)
    draw.rectangle([0, floor_y, W, H], fill=(30, 55, 25))
    # floor tiles
    for fx in range(0, W, 60):
        draw.line([(fx, floor_y), (fx, H)], fill=(25, 48, 20), width=1)
    for fy in range(floor_y, H, 50):
        draw.line([(0, fy), (W, fy)], fill=(25, 48, 20), width=1)

    # ── Plants / bioluminescent mushrooms in background ──
    for pi in range(5):
        px3 = 50 + pi * 230
        py3 = floor_y - rng.randint(60, 120)
        # plant stem
        draw.line([(px3, floor_y), (px3, py3)], fill=(40, 120, 30), width=4)
        # leaves
        for li in range(4):
            lang = math.radians(30 + li * 50)
            lx2 = px3 + int(40 * math.cos(lang))
            ly2 = py3 + li * 15 + int(20 * math.sin(lang))
            draw.line([(px3, py3 + li * 15), (lx2, ly2)], fill=(30, 160, 40), width=3)

    # Mushrooms
    for mi2 in range(4):
        mx3 = 120 + mi2 * 300
        my3 = floor_y - 30
        mc3 = [(0, 200, 255), (100, 50, 255), (0, 255, 180), (255, 100, 200)][mi2]
        draw.rectangle([mx3-3, my3, mx3+3, my3+20], fill=(180, 180, 200))
        draw.ellipse([mx3-12, my3-10, mx3+12, my3+6], fill=mc3)
        glow_alpha = int(50 + 30 * math.sin(frame_idx * 0.3 + mi2))
        draw.ellipse([mx3-20, my3-18, mx3+20, my3+14], outline=mc3, width=1)

    # ── TABLE ──
    table_x, table_y = W//2 - 220, floor_y - 90
    table_w, table_h = 440, 25

    # Table surface
    draw.rectangle([table_x, table_y, table_x + table_w, table_y + table_h],
                    fill=(90, 55, 20), outline=(120, 80, 30), width=2)
    # Table legs
    for legx in [table_x + 20, table_x + table_w - 20]:
        draw.rectangle([legx - 6, table_y + table_h, legx + 6, floor_y],
                        fill=(70, 42, 15))

    # ── Dattes Algeriennes Deglet Nour — bowl ──
    bowl_x = table_x + 60
    bowl_y = table_y - 50
    draw.ellipse([bowl_x - 55, bowl_y + 20, bowl_x + 55, bowl_y + 50],
                  fill=(180, 120, 40), outline=(200, 140, 50))
    # dates in bowl
    for di in range(12):
        dang = math.radians(di * 30)
        dx3 = bowl_x + int(30 * math.cos(dang))
        dy3 = bowl_y + 32 + int(8 * math.sin(dang))
        draw.ellipse([dx3-7, dy3-4, dx3+7, dy3+4], fill=(90, 45, 10))
        draw.ellipse([dx3-5, dy3-2, dx3+5, dy3+2], fill=(110, 55, 15))
    # label card
    draw.rectangle([bowl_x - 60, bowl_y, bowl_x + 60, bowl_y + 18],
                    fill=(5, 5, 5, 200), outline=(255, 220, 30))
    draw.text((bowl_x - 55, bowl_y + 2), "DATTES ALGÉRIENNES", font=get_font(10, True), fill=(255, 220, 30))
    draw.text((bowl_x - 35, bowl_y - 18), "DEGLET NOUR", font=get_font(11, True), fill=(255, 200, 50))

    # ── Goat milk jug ──
    milk_x = table_x + table_w - 80
    milk_y = table_y - 70
    draw.ellipse([milk_x - 25, milk_y, milk_x + 25, milk_y + 60],
                  fill=(230, 225, 215), outline=(180, 175, 165), width=2)
    draw.ellipse([milk_x - 20, milk_y, milk_x + 20, milk_y + 15],
                  fill=(220, 215, 205), outline=(180, 175, 165))
    draw.arc([milk_x + 20, milk_y + 10, milk_x + 40, milk_y + 40], 270, 90, fill=(180, 175, 165), width=3)
    draw.text((milk_x - 20, milk_y + 20), "GOAT", font=get_font(10, True), fill=(80, 60, 40))
    draw.text((milk_x - 20, milk_y + 32), "MILK", font=get_font(10, True), fill=(80, 60, 40))

    # ── ASTRONAUT ──
    ast_x = W//2 + 60
    ast_y = floor_y - 180
    # suit body
    draw.ellipse([ast_x - 35, ast_y - 10, ast_x + 35, ast_y + 90], fill=(220, 225, 230))
    # helmet
    draw.ellipse([ast_x - 30, ast_y - 50, ast_x + 30, ast_y + 10], fill=(240, 242, 245))
    draw.ellipse([ast_x - 22, ast_y - 44, ast_x + 22, ast_y + 2],
                  fill=(30, 30, 60), outline=(180, 190, 200))
    # visor reflection
    draw.arc([ast_x - 15, ast_y - 38, ast_x + 2, ast_y - 10], 200, 320, fill=(200, 220, 240), width=3)
    # arms
    draw.ellipse([ast_x - 55, ast_y, ast_x - 25, ast_y + 70], fill=(200, 205, 210))
    draw.ellipse([ast_x + 25, ast_y + 10, ast_x + 55, ast_y + 75], fill=(200, 205, 210))
    # gloves
    draw.ellipse([ast_x - 60, ast_y + 60, ast_x - 32, ast_y + 85], fill=(180, 185, 190))
    draw.ellipse([ast_x + 32, ast_y + 65, ast_x + 60, ast_y + 90], fill=(180, 185, 190))
    # legs
    draw.ellipse([ast_x - 25, ast_y + 80, ast_x - 2, ast_y + 165], fill=(200, 205, 210))
    draw.ellipse([ast_x + 2, ast_y + 80, ast_x + 25, ast_y + 165], fill=(200, 205, 210))
    # boots
    draw.ellipse([ast_x - 30, ast_y + 155, ast_x + 2, ast_y + 180], fill=(150, 155, 160))
    draw.ellipse([ast_x + 2, ast_y + 155, ast_x + 32, ast_y + 180], fill=(150, 155, 160))

    # ── Algeria flag patch on suit sleeve ──
    patch_x, patch_y = ast_x - 55, ast_y + 20
    patch_w, patch_h = 30, 20
    draw.rectangle([patch_x, patch_y, patch_x + patch_w, patch_y + patch_h],
                    fill=(255, 255, 255), outline=(100, 100, 100))
    # Flag: green | white with crescent and star
    draw.rectangle([patch_x, patch_y, patch_x + patch_w//2, patch_y + patch_h],
                    fill=(0, 100, 0))
    # crescent
    draw.ellipse([patch_x + 14, patch_y + 3, patch_x + 26, patch_y + 17],
                  fill=(255, 0, 0))
    draw.ellipse([patch_x + 16, patch_y + 3, patch_x + 26, patch_y + 17],
                  fill=(255, 255, 255))
    # star (simplified)
    draw.text((patch_x + 20, patch_y + 5), "★", font=get_font(8), fill=(255, 0, 0))
    # patch border
    draw.rectangle([patch_x, patch_y, patch_x + patch_w, patch_y + patch_h],
                    fill=None, outline=(180, 150, 50), width=1)

    # ── Celebration confetti / sparkles ──
    conf_colors = [(255, 220, 30), (0, 255, 180), (255, 100, 200), (100, 200, 255), (255, 150, 50)]
    for ci3 in range(40):
        cx3 = rng.randint(50, W - 50)
        cy3 = rng.randint(50, floor_y - 20)
        cc3 = conf_colors[ci3 % 5]
        cr3 = rng.randint(3, 8)
        if rng.random() > 0.5:
            draw.ellipse([cx3-cr3, cy3-cr3, cx3+cr3, cy3+cr3], fill=cc3)
        else:
            draw.rectangle([cx3-cr3, cy3-cr3//2, cx3+cr3, cy3+cr3//2], fill=cc3)
        # sparkle lines
        for si2 in range(4):
            sang2 = math.radians(si2 * 90 + frame_idx * 5)
            draw.line([(cx3, cy3), (cx3 + int(12*math.cos(sang2)), cy3 + int(12*math.sin(sang2)))],
                       fill=cc3, width=1)

    # ── MISSION TEXT BANNER ──
    banner_y = int(H * 0.08)
    pulse = int(10 * math.sin(frame_idx * 0.3))

    # Main title
    title_font = get_font(42, True)
    title = "MISSION 96"
    draw.text((W//2 - 125 + 2, banner_y + 2), title, font=title_font, fill=(0, 0, 0, 180))
    draw.text((W//2 - 125, banner_y), title, font=title_font, fill=(255, 220, 30))

    # Subtitle
    sub_font = get_font(22, True)
    subtitle = "GRAPHENE OASIS  •  LUNAR COLONY"
    draw.text((W//2 - 180 + 1, banner_y + 52 + 1), subtitle, font=sub_font, fill=(0, 0, 0, 160))
    draw.text((W//2 - 180, banner_y + 52), subtitle, font=sub_font, fill=(0, 230, 255))

    # Algeria credit
    alg_font = get_font(16, True)
    draw.text((W//2 - 160, banner_y + 85), "BISKRA  •  ALGERIA  •  SIFI REVOLUTION  •  2025", font=alg_font, fill=(200, 200, 100))

    # Progress pulse around title
    for pi2 in range(3):
        pr2 = 100 + pi2 * 20 + pulse
        pa2 = 60 - pi2 * 20
        draw.ellipse([W//2 - pr2, banner_y + 25 - pr2 // 3,
                       W//2 + pr2, banner_y + 25 + pr2 // 3],
                      outline=(255, 220, 30, pa2), width=1)

    # Bottom bar
    draw.rectangle([0, H - 52, W, H], fill=(0, 0, 0))
    draw_yellow_text(draw,
        f"FRAME {global_idx:02d}/85  •  SIFI-REVOLUTION-85s  •  "
        f"MISSION 96 GRAPHENE OASIS LUNAR COLONY  •  BISKRA ALGERIA  •  DATTES DEGLET NOUR",
        10, H - 44, size=15)

    img = vignette_overlay(img)
    img = draw_scanlines(img)
    return img


# ─── MAIN RENDER LOOP ──────────────────────────────────────────────────────────
def render_all_frames():
    frames = []
    print("🚀 SIFI-REVOLUTION-85s — Rendering 85 frames...")

    for i in range(1, TOTAL_FRAMES + 1):
        if 1 <= i <= 21:
            frame = make_section1(i - 1, i)
        elif 22 <= i <= 42:
            frame = make_section2(i - 22, i)
        elif 43 <= i <= 63:
            frame = make_section3(i - 43, i)
        else:  # 64–85
            frame = make_section4(i - 64, i)

        path = os.path.join(OUTPUT_DIR, f"frame_{i:03d}.png")
        frame.save(path)
        frames.append(frame)
        if i % 10 == 0 or i == 85:
            print(f"  ✅ Rendered frame {i:03d}/085")

    return frames


def save_gif(frames):
    out_path = r"C:\Users\F\Desktop\wahrane\SIFI-REVOLUTION-85s.gif"
    print(f"🎞  Saving GIF → {out_path}")
    # Resize for GIF (smaller to keep file manageable)
    gif_frames = [f.resize((640, 360), Image.LANCZOS) for f in frames]
    gif_frames[0].save(
        out_path,
        save_all=True,
        append_images=gif_frames[1:],
        optimize=True,
        duration=80,  # ~12.5 fps
        loop=0
    )
    print(f"  ✅ GIF saved: {out_path}")


def save_mp4(frames):
    out_path = r"C:\Users\F\Desktop\wahrane\SIFI-REVOLUTION-85s.mp4"
    print(f"🎬 Saving MP4 → {out_path}")
    try:
        import imageio
        writer = imageio.get_writer(
            out_path,
            fps=12,
            codec="libx264",
            quality=8,
            macro_block_size=None,
            ffmpeg_params=["-crf", "20", "-preset", "medium"]
        )
        for frame in frames:
            writer.append_data(np.array(frame))
        writer.close()
        print(f"  ✅ MP4 saved: {out_path}")
    except Exception as e:
        print(f"  ⚠️  imageio error: {e}")
        try:
            import imageio.v3 as iio
            iio.imwrite(out_path, [np.array(f) for f in frames], fps=12,
                        codec="libx264", quality=8)
            print(f"  ✅ MP4 saved (v3): {out_path}")
        except Exception as e2:
            print(f"  ❌ MP4 fallback also failed: {e2}")
            print("     → Saving frames as PNG sequence only")


if __name__ == "__main__":
    frames = render_all_frames()
    save_gif(frames)
    save_mp4(frames)
    print("\n🌙 SIFI-REVOLUTION-85s — DONE! | BISKRA → THE MOON")
    print(f"📁 Frames: {OUTPUT_DIR}")
    print(f"🎞  GIF:    C:\\Users\\F\\Desktop\\wahrane\\SIFI-REVOLUTION-85s.gif")
    print(f"🎬 MP4:    C:\\Users\\F\\Desktop\\wahrane\\SIFI-REVOLUTION-85s.mp4")
