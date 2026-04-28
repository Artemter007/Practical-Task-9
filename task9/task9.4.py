from PIL import Image

from PIL import Image, ImageDraw

img = Image.open("Кот.jpg")
draw = ImageDraw.Draw(img)
draw.text((img.width-120, img.height-30), "Watermark", fill="white")
img.save("Water_cat.jpg")

img1 = Image.open("Water_cat.jpg")
img1.show()

print("Вдяной знак справа снизу")