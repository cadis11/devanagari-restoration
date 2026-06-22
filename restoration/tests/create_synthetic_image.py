import cv2
import numpy as np
import fitz
import os

def create_synthetic_pdf(output_path):
    # Create a white image (Double page spread)
    width, height = 4000, 2800
    img = np.full((height, width), 255, dtype=np.uint8)

    # Add some "text" (black rectangles and some actual text)
    cv2.putText(img, "Devanagari Script Sample", (500, 500), cv2.FONT_HERSHEY_SIMPLEX, 5, (0,), 10)
    cv2.putText(img, "Page 1 content here...", (500, 1000), cv2.FONT_HERSHEY_SIMPLEX, 3, (0,), 5)

    cv2.putText(img, "Opposite Page Content", (2500, 500), cv2.FONT_HERSHEY_SIMPLEX, 5, (0,), 10)
    cv2.putText(img, "Page 2 content here...", (2500, 1000), cv2.FONT_HERSHEY_SIMPLEX, 3, (0,), 5)

    # Add a "stain" (large gray blob)
    cv2.circle(img, (1000, 1500), 200, (200,), -1)

    # Add some "dust" (tiny dots)
    for _ in range(50):
        x, y = np.random.randint(0, width), np.random.randint(0, height)
        cv2.circle(img, (x, y), 2, (0,), -1)

    # Save as PDF
    doc = fitz.open()
    page = doc.new_page(width=width, height=height)
    img_bytes = cv2.imencode(".png", img)[1].tobytes()
    page.insert_image(page.rect, stream=img_bytes)
    doc.save(output_path)
    doc.close()

if __name__ == "__main__":
    os.makedirs("input", exist_ok=True)
    create_synthetic_pdf("input/test_spread.pdf")
    print("Created input/test_spread.pdf")
