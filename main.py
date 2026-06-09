from PIL import Image
import sys

# ASCII characters from dark → light (more detailed)
ASCII_CHARS = "$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`'. "

def resize_image(image, new_width=100):
    """Resize image maintaining aspect ratio"""
    width, height = image.size
    ratio = height / width / 1.65  # Adjust for character height
    new_height = int(new_width * ratio)
    return image.resize((new_width, new_height))

def grayscale(image):
    """Convert to grayscale"""
    return image.convert("L")

def pixels_to_ascii(image):
    """Map pixels to ASCII characters"""
    pixels = image.getdata()
    ascii_str = ""
    for pixel in pixels:
        # Map 0-255 to ASCII_CHARS index
        ascii_str += ASCII_CHARS[pixel * len(ASCII_CHARS) // 256]
    return ascii_str

def image_to_ascii(image_path, output_file="ascii_output.txt", width=100):
    """Main conversion function"""
    try:
        # Open image
        image = Image.open(image_path)
        print(f"✅ Image loaded: {image.size}")
        
        # Process image
        image = resize_image(image, width)
        print(f"✅ Resized to: {image.size}")
        
        image = grayscale(image)
        print(f"✅ Converted to grayscale")
        
        # Convert to ASCII
        ascii_str = pixels_to_ascii(image)
        
        # Format as lines
        img_width = image.width
        ascii_img = ""
        
        for i in range(0, len(ascii_str), img_width):
            ascii_img += ascii_str[i:i+img_width] + "\n"
        
        # Save to file
        with open(output_file, "w") as f:
            f.write(ascii_img)
        
        print(f"\n✅ ASCII art saved to: {output_file}")
        print(f"📏 Dimensions: {img_width} x {len(ascii_img.split())}")
        
        # Preview (first 20 lines)
        print("\n🎨 Preview:\n")
        lines = ascii_img.split("\n")
        for line in lines[:20]:
            print(line)
        if len(lines) > 20:
            print("... (see full output in file)")
        
        return ascii_img
        
    except FileNotFoundError:
        print("❌ Error: Image file not found!")
        return None
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def main():
    """Interactive CLI"""
    print("🎨 Image to ASCII Art Converter\n")
    
    # Get image path
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
    else:
        image_path = input("Enter image path (or press Enter for 'sample.jpg'): ").strip()
        if not image_path:
            image_path = "sample.jpg"
    
    # Get width
    width_input = input("Enter ASCII width (default 100): ").strip()
    width = int(width_input) if width_input.isdigit() else 100
    
    # Convert
    image_to_ascii(image_path, width=width)

if __name__ == "__main__":
    main()