from pathlib import Path
from PIL import Image

image_path = Path(__file__).parent / "picture_ng_code.png"

with Image.open(image_path) as img:
    img.show()