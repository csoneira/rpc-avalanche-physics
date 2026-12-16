#!/usr/bin/env python3
"""Regenerate the native source crop from the exact PDF. Raw trace coordinates are manual."""
import sys, hashlib, io
from pathlib import Path
import fitz
from PIL import Image
pdf,out=map(Path,sys.argv[1:]);out.mkdir(parents=True,exist_ok=True)
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=="b094435d1dabbab7ff960c8ac613ea1a8415dcac6df3d47320d00c9c088c884f"
with fitz.open(pdf) as doc:
 assert 16 in [x[0] for x in doc[1].get_images()]
 b=doc.extract_image(16)["image"]
assert hashlib.sha256(b).hexdigest()=="219e82cb2d079d41ff173376d6f8d89d5eba79281b3118816baa5d3dfd92965c"
im=Image.open(io.BytesIO(b)).convert("L")
assert im.size==(690,887)
im.crop((365,620,505,690)).save(out/"figure_1_total_isobutane_source_crop.png",optimize=True)
assert hashlib.sha256((out/"figure_1_total_isobutane_source_crop.png").read_bytes()).hexdigest()=="25dd54c6a681e3fb048098009ccc12dec813f6e4a50ab441845413ded386cb67"
