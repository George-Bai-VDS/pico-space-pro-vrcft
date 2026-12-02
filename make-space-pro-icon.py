from sys import argv
from PIL import Image

with Image.open(argv[1]) as source:
    image = source.convert("RGBA")
image = image.crop(image.getbbox())
image.thumbnail((124, 124), Image.Resampling.LANCZOS)
canvas = Image.new("RGBA", (164, 103))
canvas.alpha_composite(image, ((canvas.width - image.width) // 2, (canvas.height - image.height) // 2))
canvas.save(argv[2])
