import cv2
import numpy as np
from restoration.config import A4_WIDTH_PX, A4_HEIGHT_PX, MARGIN_PX

def frame_page(image: np.ndarray) -> np.ndarray:
    """
    Text-anchored A4 scaling with 15mm margins.
    Does not stretch, maintains aspect ratio.
    """
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image.copy()

    # Invert to find text
    binary = cv2.bitwise_not(gray)
    coords = cv2.findNonZero(binary)

    if coords is None:
        # Blank page, just return white A4
        return np.full((A4_HEIGHT_PX, A4_WIDTH_PX), 255, dtype=np.uint8)

    x, y, w, h = cv2.boundingRect(coords)
    text_crop = image[y:y+h, x:x+w]

    # Available space within margins
    avail_w = A4_WIDTH_PX - 2 * MARGIN_PX
    avail_h = A4_HEIGHT_PX - 2 * MARGIN_PX

    # Scale factor to fit available space while maintaining aspect ratio
    scale = min(avail_w / w, avail_h / h)

    new_w = int(w * scale)
    new_h = int(h * scale)

    resized_text = cv2.resize(text_crop, (new_w, new_h), interpolation=cv2.INTER_AREA)

    # Create white A4 canvas
    canvas = np.full((A4_HEIGHT_PX, A4_WIDTH_PX), 255, dtype=np.uint8)

    # Calculate offset to center the text in the canvas
    off_x = (A4_WIDTH_PX - new_w) // 2
    off_y = (A4_HEIGHT_PX - new_h) // 2

    canvas[off_y:off_y+new_h, off_x:off_x+new_w] = resized_text

    return canvas
