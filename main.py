"""One Image Prompt That Always Works — make.fun entry.

Prints the 6-slot prompt formula and writes it to /output/entry.txt.
"""

import os

ENTRY = """THE 6-SLOT PROMPT (fill brackets, change nothing else):
[SUBJECT: one only, age+look+outfit, e.g. "woman, 30s, red raincoat"] [ACTION: one verb, mid-motion, e.g. "laughing, holding a paper map"] [SETTING: place+time+weather, e.g. "Lisbon tram stop, dawn, light rain"] [LIGHT: golden hour 3200K side light; indoors = big window left, 4500K; product = 5500K softbox 45°] [CAMERA: 85mm f/1.8, eye-level, subject fills 70% of 4:5 frame, 30% negative space on gaze side; landscape = 24mm f/8, 16:9; product = 100mm f/11, centered] [STYLE: photoreal, true colors, fine film grain]
Branches: person = natural skin, hands holding an object; animal = eye-level, catchlight in both eyes; food = 45° above, steam visible.
Never: extra fingers, warped hands, text, letters, watermark, logo, blur, duplicate subject, plastic skin.
Example: woman, 30s, red raincoat, laughing with a paper map, Lisbon tram stop at dawn in light rain, golden side light, 85mm f/1.8, photoreal."""


def main():
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
        os.chmod(out, 0o644)
    except Exception:
        # Output file is best-effort; the printed entry is the deliverable.
        pass


if __name__ == "__main__":
    main()
