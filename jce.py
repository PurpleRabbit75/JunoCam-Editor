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
parser.add_argument('-v', '--verbose',
                    action='store_true')  # on/off flag
parser.add_argument('-o', '--output', help="Path of the .png file to be exported. Defaults to ./output.png")
parser.add_argument('--no-display', help = "Disable popup preview of the edited image", action='store_true')
parser.add_argument('--no-save', help = "Disable saving the edited image to a file", action='store_true')
args = parser.parse_args()



l = load_to_list(args.filename)
# l = push_blue(l, 100, skip_black=False)
l = scale_blue(l, 4)
img = send_to_img(l)
img.format = "PNG"
if not args.no_save: img.save("output.png" if args.output == None else args.output)
if not args.no_display: img.show()
