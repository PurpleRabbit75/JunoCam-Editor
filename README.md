# JunoCam-Editor
A tool to losslessly edit files from NASA's JunoCam https://www.missionjuno.swri.edu/junocam/processing

## Dependencies

- Git (if needed, install from https://git-scm.com/install/)

- Python 3.* (if needed, install from https://www.python.org/downloads/)

- Pillow (if needed, install with `pip install pillow`)

- Numpy (if needed, isntall with `pip install numpy`)

## Installing

Git clone this repository into some suitable location on your computer. In Terminal, run:

Windows/Linux/MacOS:
```shell
cd ~/Documents/SomeConvenientFolder/
git clone https://github.com/PurpleRabbit75/JunoCam-Editor.git
```

## Usage

```shell
cd ~/Documents/SomeConvenientFolder/JunoCam-Editor/
python3 jce.py "filename.png" --args
```

### Valid Arguments

| Argument      | Flag | Effect                                 |
|---------------|------|----------------------------------------|
|`--help`       |`-h`  | Print help text                        |
|`--output`     |`-o`  | Specify path to output file            |
|`--no-display` |N/A   | Disable popup display of edited image  |
|`--no-save`    |N/A   | Disable edited image to a file         |


### Changing the Color Filter Options

This is currently one of the biggest open questions in my development process. I don't yet have a fixed plan for my color filter interface! This is what I'm considering right now:

1. I want it to be ordered. (+2, /3, +2) is very different from (+2, +2, /3)!

2. I want duplicate operations to be permitted at different places in the program.

3. Using an open standard would be nice. 

Practically, if you want to use this right now, the best way is to edit your own local copy of `jce.py`. Scroll down to the bottom until you find the lines that start with `l=`. For example, some of them might look like:

```python
l = push_blue(l, -255)
l = scale_blue(l, 4)
```

You can add as many of these lines consecutively after each other as you want. Currently, the valid functions are `push_red`, `push_green`, `push_blue`, `scale_red`, `scale_green`, and `scale_blue`. `push_` functions add the int parameter value to every pixel in the specified color. `scale_` functions multiply. 



## Internals

`imagelib.py` loads RGB data from a provided image into a 3D NumPy array. 
The first two dimensions are pixel location, and the third dimension is a triple containing RGB values encoded as `int16`. 
This is important because the algorithm opts to clip pixels into the  `[0,255]` range after they have been transformed, rather than individually checking if each transformation is valid. This improves program runtime, but means that Pillow's default `uint8` type is woefully unsuited for the task of this style of push-processing, hence the type-casting to a larger, signed integer.

All that to say, `imagelib.py` handles the conversion back into a valid array of `uint8`s, but if you dump the list and are trying to reconstruct it into an image, that's what's going on.
