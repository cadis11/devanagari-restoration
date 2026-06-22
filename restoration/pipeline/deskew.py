import cv2
import numpy as np
from scipy.ndimage import rotate

def deskew(image: np.ndarray) -> np.ndarray:
    """
    Projection-profile based skew angle detection and correction.
    Assumes image is binarized (text is 0 or 255).
    For this pipeline, background_normalize produces 255 for bg, 0 for text.
    """
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image.copy()

    # Invert for projection profile (text should be high values)
    binary = cv2.bitwise_not(gray)

    def get_score(angle):
        data = rotate(binary, angle, reshape=False, order=0)
        hist = np.sum(data, axis=1)
        score = np.sum((hist[1:] - hist[:-1]) ** 2)
        return score

    angles = np.arange(-5, 5, 0.5)
    scores = [get_score(angle) for angle in angles]
    best_angle = angles[np.argmax(scores)]

    # Correct skew
    # Use white (255) as background for rotation
    h, w = image.shape[:2]
    center = (w // 2, h // 2)
    matrix = cv2.getRotationMatrix2D(center, best_angle, 1.0)
    rotated = cv2.warpAffine(image, matrix, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=255)

    return rotated
