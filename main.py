import cv2
import pytesseract

# Set tesseract path (IMPORTANT for Windows)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Read image
image = cv2.imread("image.png")

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Optional: improve accuracy
gray = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)[1]

# OCR
text = pytesseract.image_to_string(gray,lang="eng")


print("===== DETECTED TEXT =====")
print(text)

# Show image
cv2.imshow("Image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
