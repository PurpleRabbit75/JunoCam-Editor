#!/usr/bin/python3

import argparse
from imagelib import *

parser = argparse.ArgumentParser(
    prog='JunoCam-Editor',
    description="A CLI tool to process images from NASA's JunoCam",
    )

parser.add_argument('filename', help="Path to a .png file to be processed")  
parser.add_argument('-v', '--verbose',
                    action='store_true')  # on/off flag
args = parser.parse_args()

print(args.filename)
print(args.verbose)