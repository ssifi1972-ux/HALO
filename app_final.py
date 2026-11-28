from PIL import Image
import glob

base_names = ["4", "934", "935", "937", "9332"]

def find_file(base):
    for f in glob.glob(base + ".*"):
        return f
    return base

W, H = 1280, 720  # أفقي للحكام، منسق بصريا

frames = []
for base in base_names:
    img = Image.open(find_file(base)).convert("RGB")
    # نحافظو على الشكل الأصلي، نقصو من الوسط بلا ما نعوجوها
    img_ratio = img.width / img.height
    target_ratio = W / H
    if img_ratio > target_ratio:
        # واسعة بزاف، نقصو من الجوانب
        new_w = int(img.height * target_ratio)
        left = (img.width - new_w) // 2
        img = img.crop((left, 0, left + new_w, img.height))
    else:
        # طويلة، نقصو من فوق وتحت
        new_h = int(img.width / target_ratio)
        top = (img.height - new_h) // 2
        img = img.crop((0, top, img.width, top + new_h))
    img = img.resize((W, H), Image.LANCZOS)
    frames.append(img)
    print(f"Done {base}")

frames[0].save("HALO-85s-FINAL-AFQY.gif", save_all=True, append_images=frames[1:], duration=17000, loop=0, optimize=True)
print("DONE - HALO-85s-FINAL-AFQY.gif - أفقي منسق")