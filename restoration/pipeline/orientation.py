import pytesseract
import cv2
import numpy as np

def correct_orientation(image: np.ndarray) -> np.ndarray:
    """
    pytesseract OSD-based 180° correction.
    """
    try:
        osd = pytesseract.image_to_osd(image)
        rotate = int(osd.split('\n')[2].split(': ')[1])

        # We only care about 180-degree correction as per requirement,
        # but handling any 90-deg increment is safer.
        if rotate == 90:
            return cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)
        elif rotate == 180:
            return cv2.rotate(image, cv2.ROTATE_180)
        elif rotate == 270:
            return cv2.rotate(image, cv2.ROTATE_90_COUNTERCLOCKWISE)
    except Exception:
        # If OSD fails, return original image
        pass

    return image
