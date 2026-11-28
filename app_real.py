from PIL import Image, ImageDraw
import glob, os

base_names = ["4", "934", "935", "937", "9332"]
titles = ["1 - DJELAL", "2 - RAMILA", "3 - IN SALAH", "4 - BISKRA", "5 - OUARGLA"]

def find_file(base):
    for f in glob.glob(base + ".*"):
        return f
    return base

W, H = 540, 960
frames = []

for idx, base in enumerate(base_names):
    path = find_file(base)
    img = Image.open(path).convert("RGB").resize((W, H), Image.LANCZOS)
    for i in range(85):  # 17 ثانية × 5
        frame = img.copy()
        d = ImageDraw.Draw(frame)
        d.rectangle([0,0,W,70], fill=(0,0,0))
        d.text((20,20), titles[idx], fill=(255,215,0))
        frames.append(frame)
    print(f"Done {base}")

frames[0].save("HALO-85s-REAL.gif", save_all=True, append_images=frames[1:], duration=200, loop=0)
print("DONE - HALO-85s-REAL.gif")