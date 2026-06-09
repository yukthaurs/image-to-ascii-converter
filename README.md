# 🎨 Image to ASCII Art Converter

Convert any image into beautiful ASCII art!

**Built by Yuktha Urs**

## Features

✅ **CLI Version**
- Convert images to ASCII art from command line
- Adjustable width
- Preview in terminal
- Save to file

✅ **Web Version**
- Upload images via browser
- Real-time conversion
- Download ASCII art
- Beautiful UI

## Tech Stack

- **Python** (PIL/Pillow library)
- **Flask** (Web version)
- **Image Processing** algorithms
- **ASCII mapping** techniques

## Installation
```bash
pip install Pillow Flask
```

## Usage

### CLI Version
```bash
python main.py
# Follow prompts to enter image path and width
```

### Web Version
```bash
python web_version.py
# Open browser to http://localhost:5000
```

### Create Test Images
```bash
python create_sample.py
# Creates 4 test images to try
```

## How It Works

1. **Load Image**: Opens image using PIL
2. **Resize**: Adjusts to desired ASCII width
3. **Grayscale**: Converts to black & white
4. **Map Pixels**: Maps brightness to ASCII characters
5. **Output**: Creates text representation

## ASCII Character Set
```
$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\|()1{}[]?-_+~<>i!lI;:,"^`'.
(Dark → Light)
```

## Examples

Input: Image of a face
Output:
```
@@@@@@@@@@@@@@@@
@@          @@
@@  ##  ##  @@
@@  ##  ##  @@
@@          @@
@@  ------  @@
@@@@@@@@@@@@@@@@
```

## Project Structure
```
ascii-art-converter/
├── main.py              # CLI version
├── web_version.py       # Flask web app
├── create_sample.py     # Test image generator
├── templates/
│   └── index.html      # Web interface
└── README.md
```

## Author

**Yuktha Urs**
- Portfolio: [yukthaurs.github.io](https://yukthaurs.github.io)
- GitHub: [@yukthaurs](https://github.com/yukthaurs)

## License

MIT - Feel free to use for learning!