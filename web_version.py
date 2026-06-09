from flask import Flask, render_template, request, send_file
from PIL import Image
import io
import base64

app = Flask(__name__)

ASCII_CHARS = "$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`'. "

def image_to_ascii(image, width=80):
    """Convert PIL Image to ASCII"""
    # Resize
    w, h = image.size
    ratio = h / w / 1.65
    new_height = int(width * ratio)
    image = image.resize((width, new_height))
    
    # Grayscale
    image = image.convert("L")
    
    # Convert pixels
    pixels = image.getdata()
    ascii_str = ""
    
    for pixel in pixels:
        ascii_str += ASCII_CHARS[pixel * len(ASCII_CHARS) // 256]
    
    # Format
    ascii_img = ""
    for i in range(0, len(ascii_str), width):
        ascii_img += ascii_str[i:i+width] + "\n"
    
    return ascii_img

@app.route('/', methods=['GET', 'POST'])
def index():
    ascii_art = None
    
    if request.method == 'POST':
        if 'image' not in request.files:
            return "No file uploaded!"
        
        file = request.files['image']
        
        if file.filename == '':
            return "No file selected!"
        
        try:
            # Read image
            image = Image.open(file.stream)
            
            # Get width from form
            width = int(request.form.get('width', 80))
            
            # Convert to ASCII
            ascii_art = image_to_ascii(image, width)
            
        except Exception as e:
            return f"Error: {e}"
    
    return render_template('index.html', ascii_art=ascii_art)

@app.route('/download')
def download():
    ascii_art = request.args.get('art', '')
    
    # Create text file in memory
    output = io.BytesIO()
    output.write(ascii_art.encode('utf-8'))
    output.seek(0)
    
    return send_file(
        output,
        mimetype='text/plain',
        as_attachment=True,
        download_name='ascii_art.txt'
    )

if __name__ == '__main__':
    app.run(debug=True)