from PIL import Image
import numpy as np

def load_to_list(image_path: str) -> np.ndarray:
    img = Image.open(image_path)
    arr = np.array(img, dtype=np.int16)  # Use uint16 to avoid overflow when pushing/scaling colors
    return arr

def send_to_img(image_list: np.ndarray) -> Image:
    return Image.fromarray(np.asarray(image_list, dtype=np.int16))

def display_list(image_list: np.ndarray) -> None:
    send_to_img(image_list).show()
