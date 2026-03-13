from PIL import Image
import math
import numpy as np
import sys
import argparse

# ASCII characters ordered from high value to low (default=dark mode)
old_ascii_chars = ['$', '@', 'B', '%', '8', '&', 'W', 'M', '#', '*', 'o', 'a', 'h', 'k', 'b', 'd', 'p', 'q', 'w', 'm', 'Z', 'O', '0', 'Q', 'L', 'C', 'J', 'U', 'Y', 'X', 'z', 'c', 'v', 'u', 'n', 'x', 'r', 'j', 'f', 't', '/', '\\', '|', '(', ')', '1', '{', '}', '[', ']', '?', '-', '_', '+', '~', '<', '>', 'i', '!', 'l', 'I', ';', ':', ',', '"', '^', '`', '\'', '.', ' ']
ascii_chars = ['@', '$', 'B', '8', '&', '%', 'Z', 'O', '0', 'Q', 'W', 'M', '#', 'o', 'a', 'h', 'k', 'b', 'd', 'p', 'q', 'w', 'm', 'L', 'C', 'J', 'U', 'Y', 'X', 'z', 'c', 'v', 'u', 'n', 'x', 'j', 'f', 't', '1', '{', '}', '[', ']', 'l', 'I', '_', 'i', '?', 'r', '+', '~', '<', '>', '|', '(', ')', '/', '\\', '!', ';', '*', '^', ',', '-', '`', '\'', '"', '.', ':', ' ']

# Defining Arguments
parser = argparse.ArgumentParser()
parser.add_argument("filename", type=str, help="The name of the image file in the 'input files' folder.")
parser.add_argument("-d", "--divider", type=int, default=8, help="Image resolution divider.")
parser.add_argument("-ct", "--custom-text", type=str, help="Custom text to be colored according to the image")
parser.add_argument("-t", "--threshold", type=int, default=len(ascii_chars)+1, help="The grayscale value at which the ascii characters to overide the custom text.")
parser.add_argument("-lm", "--light-mode", type=bool, action='store_true', default=False, help="Whether output is generated in light or dark mode.")

args = parser.parse_args()

# Parsing Arguments
filename = args.filename
filename_extension = filename.split(".")[-1]
resolution_divider = args.divider
custom_text = args.custom_text
threshold = args.threshold
light_mode = args.light_mode

# Getting Image and Resolution
img = Image.open(f"input images/{filename}")
width, height = img.size

# Calculating New Image Size
width, height = width//resolution_divider, height//resolution_divider
new_size = (width, height)

# Resizing Image
resized_img = img.resize(new_size, Image.BICUBIC)
resized_img.save(f"intermediate images/resized.{filename_extension}")

# Splitting Image to Grayscale and Color Versions
gs_img = resized_img.convert("L")
rgb_img = resized_img.convert("RGB")
gs_img.save(f"intermediate images/gs_img.{filename_extension}")
rgb_img.save(f"intermediate images/rgb_img.{filename_extension}")


# Print in Color without Custom Text
def print_color_ascii():
    for y in range(height):
        for x in range(width):
            # Get ascii character based on black/white value
            pixel_bw_value = gs_img.getpixel((x, y))
            fraction = 1 - (pixel_bw_value / 256)
            ascii_array_index = round(fraction * len(ascii_chars))
            ascii_char = ascii_chars[ascii_array_index-1]

            # Get RGB pixel values
            pixel_rgb_value = rgb_img.getpixel((x, y))
            r, g, b = pixel_rgb_value

            # Print color ascii
            print(f"\x1b[38;2;{r};{g};{b}m{ascii_char}\x1B[0m", end = '')
            # print(r,g,b)
        print('')

# Print in Color with Custom Text
def print_custom_color_ascii():
    for y in range(height):
        for x in range(width):
            pixel_bw_value = gs_img.getpixel((x, y))
            fraction = 1 - (pixel_bw_value / 256)
            ascii_array_index = round(fraction * len(ascii_chars))
            if ascii_array_index < threshold:
                ascii_char = custom_text[x%len(custom_text)]
            else:
                ascii_char = ascii_chars[ascii_array_index-1]

            # Get RGB pixel values
            pixel_rgb_value = rgb_img.getpixel((x, y))
            r, g, b = pixel_rgb_value

            # Print color ascii
            print(f"\x1b[38;2;{r};{g};{b}m{ascii_char}\x1B[0m", end = '')
        print('')

# Print in Color without Custom Text (Light Mode)
def print_color_ascii_light_mode():
    for y in range(height):
        for x in range(width):
            # Get ascii character based on black/white value
            pixel_bw_value = gs_img.getpixel((x, y))
            fraction = (pixel_bw_value / 256)
            ascii_array_index = round(fraction * len(ascii_chars))
            ascii_char = ascii_chars[ascii_array_index-1]

            # Get RGB pixel values
            pixel_rgb_value = rgb_img.getpixel((x, y))
            r, g, b = pixel_rgb_value

            # Print color ascii
            print(f"\x1b[38;2;{r};{g};{b}m{ascii_char}\x1B[0m", end = '')
            # print(r,g,b)
        print('')

# Print in Color with Custom Text (Light Mode)
def print_custom_color_ascii_light_mode():
    for y in range(height):
        for x in range(width):
            pixel_bw_value = gs_img.getpixel((x, y))
            fraction = (pixel_bw_value / 256)
            ascii_array_index = round(fraction * len(ascii_chars))
            if ascii_array_index < threshold:
                ascii_char = custom_text[x%len(custom_text)]
            else:
                ascii_char = ascii_chars[ascii_array_index-1]

            # Get RGB pixel values
            pixel_rgb_value = rgb_img.getpixel((x, y))
            r, g, b = pixel_rgb_value

            # Print color ascii
            print(f"\x1b[38;2;{r};{g};{b}m{ascii_char}\x1B[0m", end = '')
        print('')



# Filtering what the output should be
if not light_mode:
    if custom_text == None:
        print_color_ascii()
    else:
        print_custom_color_ascii()
else:
    if custom_text == None:
        print_color_ascii_light_mode()
    else:
        print_custom_color_ascii_light_mode()
