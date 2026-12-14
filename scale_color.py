import numpy as np


def scale_color(arr: np.ndarray, scale_factor: int, rgb_index: int) -> np.ndarray: 
    # There is no skip black or skip white because multiplying black pixels (ie, [0,0,0]) yields more black pixels, and multiplying by white rounds down to 255
    arr[..., rgb_index] = arr[..., rgb_index] * scale_factor      # Multiply all values of the color specified by rgb_index by adding scale_factor
    arr[..., rgb_index] = np.clip(arr[..., rgb_index], 0, 255)   # Trim down the whole array so that none of the modified pixels have a color value <0 or >255. Practically, this means that large values of scale_factor will just blow out
    return arr  


def scale_red(arr: np.ndarray, scale_factor: int) -> np.ndarray: return scale_color(arr, scale_factor, 0)
def scale_green(arr: np.ndarray, scale_factor: int) -> np.ndarray: return scale_color(arr, scale_factor, 1)
def scale_blue(arr: np.ndarray, scale_factor: int) -> np.ndarray: return scale_color(arr, scale_factor, 2)