from PIL import Image, ImageEnhance

for i in range(1, 6):
    img = Image.open(f"ФОТО ЗАДАНИЕ 9.3/{i}.png")
    enhancer = ImageEnhance.Contrast(img)
    result = enhancer.enhance(1.5)
    result.save(f"НОВЫЕ ФОТО ЗАДАНИЯ 9.3/new_{i}.jpg")