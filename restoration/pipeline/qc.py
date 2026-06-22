import numpy as np
import cv2
import os

def is_blank(image: np.ndarray, threshold: float = 0.001) -> bool:
    """
    Detects if a page is fully blank.
    threshold: fraction of non-white pixels.
    """
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Invert to have text as non-zero
    binary = np.where(image < 200, 255, 0)
    non_zero = np.count_nonzero(binary)
    total = image.size

    return (non_zero / total) < threshold

def verify_output(expected_count: int, output_path: str) -> bool:
    """
    Verify output file exists and page count matches expected.
    """
    if not os.path.exists(output_path):
        return False

    import fitz
    try:
        doc = fitz.open(output_path)
        actual_count = len(doc)
        doc.close()
        return actual_count == expected_count
    except Exception:
        return False
