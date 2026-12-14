# JunoCam-Editor
A tool to losslessly edit files from NASA's JunoCam https://www.missionjuno.swri.edu/junocam/processing

## Dependencies

- Git (if needed, install from https://git-scm.com/install/)

- Python 3.* (if needed, install from https://www.python.org/downloads/)

- Pillow (if needed, install with `pip install pillow`)

- Numpy (if needed, isntall with `pip install numpy`)

## Installing

Git clone the repository into some suitable location on your computer. 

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

## Internals

`imagelib.py` loads RGB data from a provided image into a 3D NumPy array. 
The first two dimensions are pixel location, and the third dimension is a triple containing RGB values encoded as `int16`. 
This is important because the algorithm opts to clip pixels into the  `[0,255]` range after they have been transformed, rather than individually checking if each transformation is valid. This improves program runtime, but means that Pillow's default `uint8` type is woefully unsuited for the task of this style of push-processing, hence the type-casting to a larger, signed integer.

All that to say, `imagelib.py` handles the conversion back into a valid array of `uint8`s, but if you dump the list and are trying to reconstruct it into an image, that's what's going on.
