from PIL import Image

image = Image.open("Кот.jpg")

width, height = image.size

img_del3 = image.resize((width // 3, height // 3))
img_del3.save("image_del3.png")

img3 = Image.open("image_del3.png")
img3.show()

image_h = image.transpose(Image.FLIP_LEFT_RIGHT)
image_h.save("image_h.png")

image_h.show()

image_w = image.transpose(Image.FLIP_TOP_BOTTOM)
image_w.save("image_w.png")

image_w.show()