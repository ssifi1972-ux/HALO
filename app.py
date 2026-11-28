import os
from PIL import Image, ImageDraw

W, H = 1920, 1080
TOTAL_SECONDS = 85

scenes = [
    {"start":0, "end":25, "img":"scene1", "text":"SHADOWED REGION -230C | DRILL 10cm HEAT 150C | LIQUID N2 -196C THERMAL SHOCK 346C CRACKS ICE | ULTRASONIC 40kHz | COLD TRAP | H2O->H2+O2"},
    {"start":25, "end":55, "img":"scene2", "text":"96 WASTE BAGS | CONVEYOR + ULTRASONIC | CRACKING TANKS | QUARTZ TUBE 1000C CVD | N2+CO2 | WASTE->GRAPHENE 200x STEEL"},
    {"start":55, "end":70, "img":"scene3", "text":"GOLDEN DOME | O2 21% CO2 0.04% | 14.7 PSI NOMINAL"},
    {"start":70, "end":85, "img":"scene4", "text":"DAY 85 SMALL CELEBRATION | DATES+GOAT MILK | 96 BAGS TRANSFORMED | ISRU COMPLETE"},
]

os.makedirs("frames", exist_ok=True)

for sec in range(TOTAL_SECONDS):
    img = Image.new("RGB",(W,H),(10,15,30))
    draw = ImageDraw.Draw(img)
    cur = [s for s in scenes if s["start"] <= sec < s["end"]][0]
    draw.text((50,50), f"SEC {sec}/85 - {cur['img']}", fill=(0,255,200))
    draw.text((50,100), cur["text"][:90], fill=(255,255,255))
    draw.text((50,140), cur["text"][90:180], fill=(200,200,200))
    prog_w = int(W * (sec/85))
    draw.rectangle([(0,H-12),(prog_w,H)], fill=(0,255,200))
    img.save(f"frames/frame_{sec:03d}.jpg")
    print(f"Frame {sec}/85 done")

print("كملنا 85 فريم! - SIFI wahrane")