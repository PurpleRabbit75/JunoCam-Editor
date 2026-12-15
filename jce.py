#!/usr/bin/python3

# Import libraries
import argparse
from imagelib import *
from push_color import *
from scale_color import *

# Define CLI syntax
parser = argparse.ArgumentParser(
    prog='JunoCam-Editor',
    description="A CLI tool to process images from NASA's JunoCam",
    )

parser.add_argument('filename', help="Path to a .png file to be processed")  
parser.add_argument('-o', '--output', help="Path of the .png file to be exported. Defaults to ./output.png")
parser.add_argument('--no-display', help = "Disable popup preview of the edited image", action='store_true')
parser.add_argument('--no-save', help = "Disable saving the edited image to a file", action='store_true')
args = parser.parse_args()


# Load and process iamge into np arrays, then manipulate it.
l = load_to_list(args.filename)
l = push_blue(l, -100)
l = scale_blue(l, 0.25)
# l = scale_green(l, 0.1)
# Scaling seems to be better than pushing when the goal is sharper definition!

# Save and/or display the image
img = send_to_img(l)
img.format = "PNG"
if not args.no_save: img.save("output.png" if args.output == None else args.output)
if not args.no_display: img.show()
