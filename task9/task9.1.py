from PIL import Image

image = Image.open("Кот.jpg")
image.show()

print(f"Размер картинки равен: {image.size}")
print(f"Формат картинки: {image.format}")
print(f"Цветовая модель картинки равна: {image.mode}")