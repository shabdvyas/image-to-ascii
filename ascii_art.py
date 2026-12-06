"""Image to ASCII Art — by Shabd Vyas. Needs: pip install Pillow"""
import sys

CHARS = "@%#*+=-:. "

def to_ascii(path, width=100):
    from PIL import Image
    img = Image.open(path).convert("L")
    ratio = img.height / img.width * 0.5
    img = img.resize((width, int(width * ratio)))
    pixels = list(img.getdata())
    art = "".join(CHARS[p * (len(CHARS) - 1) // 255] for p in pixels)
    for i in range(0, len(art), width):
        print(art[i:i + width])

if __name__ == "__main__":
    to_ascii(sys.argv[1] if len(sys.argv) > 1 else "photo.jpg")
