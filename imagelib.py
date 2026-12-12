from PIL import Image

def load_to_list(image_path: str) -> list:
    with Image.open(image_path) as im:
        data = list(im.getdata())
    return data

