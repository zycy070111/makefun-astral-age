"""ASTRAL AGE — make.fun entry for u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.

Copies the sheet of stills (keyframes.jpg, made from video.mp4 with the
exact commands in the competition's RULES.txt) to /output/entry.png.
Standard library only.
"""
import os
import shutil

out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), "keyframes.jpg"), out)
print(out)
