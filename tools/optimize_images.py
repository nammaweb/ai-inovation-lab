"""One-off image pipeline: reads originals from a folder and writes optimised WebP into /images.
Usage: python3 tools/optimize_images.py <folder-with-originals>"""
import sys, os
from PIL import Image
U = sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/uploads"
OUT = os.path.join(os.path.dirname(__file__), "..", "images")
# name: (source file, widths, optional crop box)
J = {
 "founder-portrait": ("Confident_Founder_in_a_Modern_Office.png", [480, 900], None),
 "founder-office": ("WhatsApp_Image_2026-11-28_at_4_03_27_PM.jpeg", [640, 1280], None),
 "team-research-lab": ("WhatsApp_Image_2026-11-28_at_4_03_27_PM__1_.jpeg", [640, 1280], None),
 "computer-lab-session": ("WhatsApp_Image_2026-11-28_at_4_03_26_PM__1_.jpeg", [640, 1280], None),
 "college-session-projector": ("IMG_8936.jpg", [640, 1280], None),
 "college-session-talk": ("WhatsApp_Image_2026-10-18_at_12_59_20_PM__4_.jpeg", [640, 1280], None),
 "college-group-photo": ("WhatsApp_Image_2026-09-01_at_9_59_03_AM.jpeg", [640, 1280], None),
 "industry-event-audience": ("WhatsApp_Image_2026-10-18_at_12_59_20_PM__2_.jpeg", [640, 1280], None),
 "kgtti-skill-programme": ("WhatsApp_Image_2026-10-18_at_12_59_20_PM__3_.jpeg", [640, 1146], (24, 80, 1170, 876)),
 "branch-collage": ("WhatsApp_Image_2026-11-28_at_4_03_26_PM.jpeg", [600, 1200], None),
 "iso-21001-certificate": ("IMG_1065.PNG", [640, 1170], None),
 "startup-india-certificate": ("IMG_1956.PNG", [640, 1127], None),
 "itbt-karnataka-logo": ("itbt_karnataka_logo.jpeg", [300, 554], None),
 "logo-full": ("6127c23d-0815-4010-a9d6-9b8adfc1348f.jpg", [320, 640], None),
 "team-with-guests": ("IMG_9185.PNG", [640, 1170], None),
 "logo-icon": ("6127c23d-0815-4010-a9d6-9b8adfc1348f.jpg", [128, 256], (300, 190, 960, 700)),
 "logo-mark": ("6127c23d-0815-4010-a9d6-9b8adfc1348f.jpg", [400, 800], (270, 190, 990, 900)),
}
sizes = {}
for name, (src, widths, crop) in J.items():
    im = Image.open(os.path.join(U, src)).convert("RGB")
    if crop: im = im.crop(crop)
    for w in widths:
        w = min(w, im.width)
        h = round(im.height * w / im.width)
        im.resize((w, h), Image.LANCZOS).save(os.path.join(OUT, f"{name}-{w}.webp"), "WEBP", quality=80, method=6)
        sizes.setdefault(name, []).append((w, h))
print(sizes)
