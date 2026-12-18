#!/usr/bin/python3

# Import libraries
import argparse
import json
from imagelib import *
from push_color import *
from scale_color import *
from parse_ops import translate_ops

# Define CLI syntax
parser = argparse.ArgumentParser(
    prog='JunoCam-Editor',
    description="A CLI tool to process images from NASA's JunoCam",
    )

parser.add_argument('image', help="Path to a .png file to be processed")  
parser.add_argument('operations', help="Path to a JSON file containing image alteration operations")  
parser.add_argument('-o', '--output', help="Path of the .png file to be exported. Defaults to ./output.png")
parser.add_argument('--no-display', help = "Disable popup preview of the edited image", action='store_true')
parser.add_argument('--no-save', help = "Disable saving the edited image to a file", action='store_true')

args = parser.parse_args()

# Load in the operations dictionary from the JSON file specified in the CLI arguments
with open(args.operations, "r") as ops_file:
    operations_dict = json.load(ops_file)

# Load and process the image into np arrays, then manipulate it according to the parsed operations string.
operations_str = translate_ops(operations_dict)
l = load_to_list(args.image)
exec(operations_str)

# Save and/or display the image
img = send_to_img(l)
img.format = "PNG"
if not args.no_save: img.save("output.png" if args.output == None else args.output)
if not args.no_display: img.show()


# python3 jce.py 17661-ImageSet\ImageSet\JNCE_2025127_72C00028_V01-mapprojected.png operations.json --no-save 