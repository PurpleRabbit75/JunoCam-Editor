from PIL import Image
import numpy as np

def load_to_list(image_path: str) -> np.ndarray:
    img = Image.open(image_path)
    img.convert("RGB")  # Convert to RGB if not already
    arr = np.array(img, dtype=np.int16)  # Use int16 to avoid overflow when pushing/scaling colors
    return arr

def send_to_img(image_list: np.ndarray) -> Image:
    return Image.fromarray(np.clip(image_list, 0, 255).astype(np.uint8)) # Pillow requires the uint8 datatype...

def display_list(image_list: np.ndarray) -> None:
    send_to_img(image_list).show()
