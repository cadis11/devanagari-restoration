import cv2
import numpy as np
from restoration.config import A4_WIDTH_PX, A4_HEIGHT_PX

def add_page_number(image: np.ndarray, page_num: int) -> np.ndarray:
    """
    [ N ] centered at bottom of each page.
    """
    text = f"[ {page_num} ]"
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = 1.0
    thickness = 2
    color = (0,) # Black in grayscale

    # Get text size
    (text_w, text_h), baseline = cv2.getTextSize(text, font, font_scale, thickness)

    # Position: bottom center
    x = (A4_WIDTH_PX - text_w) // 2
    y = A4_HEIGHT_PX - 100 # 100px from bottom

    # Ensure image is in a format cv2.putText can handle (e.g., uint8)
    if image.dtype != np.uint8:
        image = image.astype(np.uint8)

    cv2.putText(image, text, (x, y), font, font_scale, color, thickness, cv2.LINE_AA)

    return image
