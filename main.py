from PIL import Image
import pytesseract
import os


pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text(image_path):
    if not os.path.exists(image_path):
        return f"Error: file '{image_path}' not found."

    try:
        img = Image.open(image_path)
        text = pytesseract.image_to_string(img)
        return text.strip() 
    except Exception as e:
        return f"Error processing image: {e}"

if __name__ == "__main__":
    image_path = input("Enter the image path: ").strip()
    text = extract_text(image_path)
    print("\n=== Extracted Text ===\n")
    print(text)
