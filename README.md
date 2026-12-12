# JunoCam-Editor
A tool to losslessly edit files from NASA's JunoCam https://www.missionjuno.swri.edu/junocam/processing

## Dependencies

- Git (if needed, install from https://git-scm.com/install/)

- Python 3.* (if needed, install from https://www.python.org/downloads/)

- Pillow (if needed, install with `pip install pillow`)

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

| Argument | Effect           |
|----------|------------------|
|`--help`  | Print help text  |
<!-- | macOS    | `brew install`   |
| Linux    | `apt install`    | -->