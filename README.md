# JunoCam-Editor
A tool to losslessly apply custom filters and processing algorithms to files from NASA's JunoCam https://www.missionjuno.swri.edu/junocam/processing



This project was built with &nbsp; [![No AI](https://www.aihonestybadge.com/badges/no-ai-small.svg)](https://www.aihonestybadge.com/no-ai-badge). This applies to code, docs, data files, examples, templates, and everything else in the project.

Learn more about what this means at [https://www.aihonestybadge.com/no-ai-badge](https://www.aihonestybadge.com/no-ai-badge)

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
python3 jce.py "image.png" "operations.json" --args
```

### Valid Arguments

| Argument      | Flag | Effect                                 |
|---------------|------|----------------------------------------|
|`--help`       |`-h`  | Print help text and exit               |
|`--output`     |`-o`  | Specify path to output file            |
|`--no-display` | N/A  | Disable popup display of edited image  |
|`--no-save`    | N/A  | Disable saving edited image to a file  |


### Changing the Color Filter Options

You can control which operations are applied to the image you supply by giving the program an `operations.json` file. An example `operations.json` file might look like this:

```json
[
    {"push_red": 20},
    {"push_green": -30},
    {"scale_red": 0.314},
    {"push_red": -10},
    {"scale_blue": 4}
]
```

The syntax is a simple JSON array of objects. Each object consists of a key-value pair, where the name of the key is one of the predefined functions available to the program and the value is an integer or double. 

You can add as many of these lines consecutively after each other as you want, and they are executed in order from top to bottom. Currently, the valid functions are `push_red`, `push_green`, `push_blue`, `scale_red`, `scale_green`, and `scale_blue`. `push_` functions add the int parameter value to every pixel in the specified color. `scale_` functions multiply.

For example, consider the following 2x2 pixel image comprised of `(r, g, b)` triplets:

```python
[
    [(1, 2, 3), (4, 5, 6)],
    [(7, 8, 9), (10, 11, 12)]
]
```

Using `push_red(5)` would add the int 5 to every value in every triplet at index 0--the "r" value:

```python
[
    [(6, 2, 3), (9, 5, 6)],
    [(12, 8, 9), (15, 11, 12)]
]
```

The scale functions multiply the values of the relevant color by some scalar of type `int` or `float`.

If instead I used `scale_blue(2.0)` or `scale_blue(2)`, I would get:

```python
[
    [(1, 2, 6), (4, 5, 12)],
    [(7, 8, 18), (10, 11, 24)]
]
```


## Internals

### Encoding Images as Arrays

`imagelib.py` loads RGB data from a provided image into a 3D NumPy array. 
The first two dimensions are pixel location, and the third dimension is a triple containing RGB values encoded as `int16`. 
This is important because the algorithm opts to clip pixels into the  `[0,255]` range after they have been transformed, rather than individually checking if each transformation is valid. This improves program runtime, but means that Pillow's default `uint8` type is woefully unsuited for the task of this style of push-processing, hence the type-casting to a larger, signed integer.

All that to say, `imagelib.py` handles the conversion back into a valid array of `uint8`s, but if you dump the list and are trying to reconstruct it into an image, that's what's going on.

### Processing the Operations File

`parse_ops.py` takes the `operations.json` file and validates it. If you feel comfortable doing so, you may extend the functionality of the program by opening `parse_ops.py` and replacing the function `validate_ops` with the following line:

```python
def validate_ops(operations: list[dict[str, str]]): return True
```

This will prevent the program from validating the key-value pairs. This is relevant because everything in the key-value pairs gets assembled into a string by `translate_ops` and then passed right to Python `exec()`. This has two effects:

1. It allows you to extend the capabilities of the program by inserting arbitrary Python code into the program runtime

2. It allows malicious `operations.json` files to run arbitrary Python code on your computer!

In other words, if you keep the normal validation options, you can happily use whatever random `operations.json` files you find on the internet. If you disable validation, any `operations.json` file you find on the internet is potentially a chunk of executable code that you are running, so make sure you look over it first before running somebody else's code on your computer!