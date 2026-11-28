from PIL import Image, ImageDraw
import os

W, H = 1280, 720
os.makedirs("frames", exist_ok=True)

scenes = [
    (0, 20, (120, 80, 40), "DJELAL - Stone Mountain - Tebessa"),
    (20, 40, (200, 170, 60), "ER-RAMILA - Wheat - Golden Land"),
    (40, 60, (180, 70, 30), "IN SALAH - Mars - Tent - Tuareg - Tea on Fire"),
    (60, 80, (40, 120, 60), "BISKRA - Oasis - Deglet Nour - Quran on Wooden Tablet"),
    (80, 100, (230, 140, 40), "OUARGLA - 50C - Camels - Horses - Sheep - Colorful Women"),
]

for i in range(100):
    for s, e, color, text in scenes:
        if s <= i < e:
            bg = color
            txt = text
            break
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)
    d.rectangle([0, H-120, W, H], fill=(0,0,0))
    d.text((20, 20), f"HALO 85s - Frame {i+1}/85 - H2 CRACKING 120K", fill=(255,255,255))
    d.text((20, H-100), txt, fill=(255,255,255))
    d.text((20, H-60), txt, fill=(255,255,200))
    img.save(f"frames/frame_{i:03d}.jpg")
    print(f"Frame {i+1}/100")

frames = [Image.open(f"frames/frame_{i:03d}.jpg") for i in range(100)]
frames[0].save("HALO-85s-COLOR.gif", save_all=True, append_images=frames[1:], duration=400)
print("DONE - HALO-85s-COLOR.gif")-è