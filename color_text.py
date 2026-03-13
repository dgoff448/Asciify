import sys
import numpy as np
from PIL import Image

def printc(msg: str, pixel: tuple[int, int, int]):
    r, g, b = pixel
    print(f"\x1b[38;2;{r};{g};{b}m{msg}\x1B[0m", end = '')

if len(sys.argv) < 2:
    print('usage: color_text.py path_to_file')
    exit()
    
img = Image.open(sys.argv[1]).convert("RGB")
pixels = np.asarray(img)

for row in pixels:
    for p in row:
        printc('$', p[:3])
    print('')