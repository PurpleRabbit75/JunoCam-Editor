import numpy as np

# def push_color(arr: np.ndarray, push_factor: int, rgb_index: int, skip_black: bool) -> np.ndarray:
#     channel = arr[..., rgb_index].astype(np.int16)
#     widened = np.where((channel != 255 and skip_black) or True, channel + push_factor, channel)
#     arr[..., rgb_index] = np.clip(widened, 0, 255)
#     return arr

# def push_color(arr: np.ndarray, push_factor: int, rgb_index: int, skip_black: bool) -> np.ndarray:
#     bigger_ints = arr[..., rgb_index].astype(np.int16)
#     for i in range(np.size(arr, 3)):
#         if not (arr[..., i] == 255 and skip_black):
#             arr[..., i] = arr[..., i] + push_factor
#     arr[..., rgb_index] = np.clip(arr[..., rgb_index], 0, 255)

def push_color(arr: np.ndarray, push_factor: int, rgb_index: int, skip_black: bool) -> np.ndarray:
    arr[..., rgb_index] = arr[..., rgb_index] + push_factor      # Bump up all values of the color specified by rgb_index by adding push_factor
    arr[..., rgb_index] = np.clip(arr[..., rgb_index], 0, 255)   # Trim down the whole array so that none of the modified pixels have a color value <0 or >255. Practically, this means that large absolute values of push_factor will just blow out
    if skip_black:                                               # Optionally, do not apply scaling rules to perfectly black pixels
        formerly_black = [0, 0, 0]
        formerly_black[rgb_index] = push_factor
        formerly_black=np.array(formerly_black)
        eq = arr == formerly_black
        mask = eq.all(axis=-1)
        arr[mask] = np.array([0,0,0])
    return arr  


def push_red(arr: np.ndarray, push_factor: int, skip_black = True) -> np.ndarray: return push_color(arr, push_factor, 0, skip_black)
def push_green(arr: np.ndarray, push_factor: int, skip_black = True) -> np.ndarray: return push_color(arr, push_factor, 1, skip_black)
def push_blue(arr: np.ndarray, push_factor: int, skip_black = True) -> np.ndarray: return push_color(arr, push_factor, 2, skip_black)