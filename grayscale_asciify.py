from PIL import Image
import math
import sys

old_ascii_chars = ['$', '@', 'B', '%', '8', '&', 'W', 'M', '#', '*', 'o', 'a', 'h', 'k', 'b', 'd', 'p', 'q', 'w', 'm', 'Z', 'O', '0', 'Q', 'L', 'C', 'J', 'U', 'Y', 'X', 'z', 'c', 'v', 'u', 'n', 'x', 'r', 'j', 'f', 't', '/', '\\', '|', '(', ')', '1', '{', '}', '[', ']', '?', '-', '_', '+', '~', '<', '>', 'i', '!', 'l', 'I', ';', ':', ',', '"', '^', '`', '\'', '.', ' ']
ascii_chars = ['@', '$', 'B', '8', '&', '%', 'Z', 'O', '0', 'Q', 'W', 'M', '#', 'o', 'a', 'h', 'k', 'b', 'd', 'p', 'q', 'w', 'm', 'L', 'C', 'J', 'U', 'Y', 'X', 'z', 'c', 'v', 'u', 'n', 'x', 'j', 'f', 't', '1', '{', '}', '[', ']', 'l', 'I', '_', 'i', '?', 'r', '+', '~', '<', '>', '|', '(', ')', '/', '\\', '!', ';', '*', '^', ',', '-', '`', '\'', '"', '.', ':', ' ']

def convert_to_grayscale(image) -> Image:
    return image.convert("L")

image_path = sys.argv[1]
resolution_divider = int(sys.argv[2])
img = Image.open(f"input images/{image_path}")

width, height = img.size

width, height = width//resolution_divider, height//resolution_divider
new_size = (width, height)

resized_img = img.resize(new_size, Image.BICUBIC)
resized_img.save(f"intermediate images/resized.{image_path.split(".")[-1]}")

gs_img = convert_to_grayscale(resized_img)
gs_img.save(f"intermediate images/gs_img.{image_path.split(".")[-1]}")

with open('output.txt', 'w') as f:


    for y in range(height):
        line = ""
        for x in range(width):
            pixel_value = gs_img.getpixel((x, y))
            fraction = 1 - (pixel_value / 256)
            ascii_array_index = round(fraction * len(ascii_chars))
            line += ascii_chars[ascii_array_index-1]
        line += "\n"
        f.write(line)
f.close()
        
