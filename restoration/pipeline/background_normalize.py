import numpy as np
import cv2
from scipy.ndimage import maximum_filter
from restoration.config import BG_NORM_KERNEL_LARGE, BG_NORM_KERNEL_SMALL

def normalize_background(image: np.ndarray) -> np.ndarray:
    """
    Two-pass background normalization to remove stains and bleed-through.

    :param image: Grayscale image array (0-255).
    :return: Binarized image array.
    """
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image.copy()

    # Pass 1: Large kernel to handle uneven background and major stains
    bg_large = maximum_filter(gray, size=BG_NORM_KERNEL_LARGE)
    # Avoid division by zero
    norm1 = np.uint8(cv2.divide(gray, bg_large, scale=255))

    # Pass 2: Small kernel to handle finer bleed-through
    bg_small = maximum_filter(norm1, size=BG_NORM_KERNEL_SMALL)
    norm2 = np.uint8(cv2.divide(norm1, bg_small, scale=255))

    # Final Binarization
    # Since we want text (dark) on white (255), and the division makes bg white (255)
    # We use Otsu's thresholding on the normalized image
    _, binary = cv2.threshold(norm2, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    return binary
