from PIL import Image
import os

frames = []
for i in range(85):
    p = f"frames/frame_{i:03d}.jpg"
    if os.path.exists(p):
        frames.append(Image.open(p))

frames[0].save("SIFI-85s.gif", save_all=True, append_images=frames[1:], duration=500, loop=0)
print("DONE - SIFI-85s.gif created in wahrane")