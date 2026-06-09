from PIL import Image, ImageDraw

img = Image.new("RGB", (300, 300), color="white")
draw = ImageDraw.Draw(img)

# draw shapes (better than text)
draw.rectangle([50, 50, 250, 250], outline="black", width=5)
draw.line((0, 0, 300, 300), fill="black", width=3)

img.save("sample.jpg")