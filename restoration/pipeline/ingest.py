import fitz
import numpy as np
import cv2
from typing import List
from restoration.config import DPI

def ingest_pdf(pdf_path: str) -> List[np.ndarray]:
    """
    Load each page of input PDF at 300 DPI as an image array.
    """
    doc = fitz.open(pdf_path)
    images = []
    for page in doc:
        # 300 DPI = 300 / 72 = 4.1666... zoom factor
        zoom = DPI / 72
        mat = fitz.Matrix(zoom, zoom)
        pix = page.get_pixmap(matrix=mat)

        # Convert pixmap to numpy array
        img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)

        # If RGBA, convert to RGB
        if pix.n == 4:
            img = cv2.cvtColor(img, cv2.COLOR_RGBA2RGB)

        images.append(img)

    doc.close()
    return images
