import fitz
import numpy as np
import cv2
from typing import List

def compile_pdf(images: List[np.ndarray], output_path: str):
    """
    Compile restored pages into final PDF.
    """
    doc = fitz.open()
    for img in images:
        # Convert grayscale to RGB for fitz if necessary
        if len(img.shape) == 2:
            img_rgb = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
        else:
            img_rgb = img

        # Create a new page
        height, width = img_rgb.shape[:2]
        page = doc.new_page(width=width, height=height)

        # Insert image
        img_bytes = cv2.imencode(".png", img_rgb)[1].tobytes()
        page.insert_image(page.rect, stream=img_bytes)

    doc.save(output_path)
    doc.close()
