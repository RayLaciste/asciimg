from PIL import Image
import sys
import numpy as np

img_arg = sys.argv[1]

im = Image.open(img_arg)

width, height = im.size
new_w = 200
new_h = int(height * (new_w / width))
im = im.resize((new_w, new_h), Image.BICUBIC)

scale = "$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`\'."
scale = scale[::-1]

output = []
for i in range(0, new_h):
    cur_row = []
    for j in range(0, new_w):
        pix_vals = im.getpixel((j, i)) # (r, g, b)
        normalized = sum(pix_vals) / (len(pix_vals) * 255)

        scaled = int((normalized) * 69)
        new_char = scale[scaled-1]
        cur_row.append(new_char)
    output.append(cur_row)
    cur_row = []

array_string = '\n'.join([''.join(map(str, row)) for row in output])

with open('output.txt', 'w') as file:
    file.write(array_string)

