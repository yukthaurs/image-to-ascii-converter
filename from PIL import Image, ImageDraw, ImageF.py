from PIL import Image, ImageDraw, ImageFont

def create_test_images():
    """Create various test images for ASCII conversion"""
    
    # Image 1: Simple shapes
    img1 = Image.new("RGB", (400, 400), color="white")
    draw = ImageDraw.Draw(img1)
    
    # Draw shapes
    draw.rectangle([50, 50, 350, 350], outline="black", width=8)
    draw.ellipse([100, 100, 300, 300], outline="black", width=6)
    draw.line((0, 0, 400, 400), fill="black", width=4)
    draw.line((400, 0, 0, 400), fill="black", width=4)
    
    img1.save("test_shapes.jpg")
    print("✅ Created: test_shapes.jpg")
    
    # Image 2: Gradient
    img2 = Image.new("L", (400, 400))
    pixels = img2.load()
    
    for i in range(400):
        for j in range(400):
            pixels[i, j] = int((i + j) / 2 * 255 / 400)
    
    img2.save("test_gradient.jpg")
    print("✅ Created: test_gradient.jpg")
    
    # Image 3: Text
    img3 = Image.new("RGB", (600, 200), color="white")
    draw = ImageDraw.Draw(img3)
    
    # Try to use default font, fallback if not available
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 60)
    except:
        font = ImageFont.load_default()
    
    draw.text((50, 70), "YUKTHA", fill="black", font=font)
    
    img3.save("test_text.jpg")
    print("✅ Created: test_text.jpg")
    
    # Image 4: Smiley face
    img4 = Image.new("RGB", (400, 400), color="white")
    draw = ImageDraw.Draw(img4)
    
    # Face
    draw.ellipse([50, 50, 350, 350], outline="black", width=5)
    # Eyes
    draw.ellipse([120, 120, 160, 160], fill="black")
    draw.ellipse([240, 120, 280, 160], fill="black")
    # Smile
    draw.arc([100, 150, 300, 300], start=0, end=180, fill="black", width=5)
    
    img4.save("test_smiley.jpg")
    print("✅ Created: test_smiley.jpg")

if __name__ == "__main__":
    create_test_images()
    print("\n🎨 Test images created! Try converting them:")
    print("   python main.py test_shapes.jpg")
    print("   python main.py test_gradient.jpg")
    print("   python main.py test_text.jpg")
    print("   python main.py test_smiley.jpg")