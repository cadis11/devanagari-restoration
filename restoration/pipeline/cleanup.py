import cv2
import numpy as np

def cleanup_noise(image: np.ndarray, min_area: int = 10) -> np.ndarray:
    """
    Connected-component noise removal, applied AFTER normalization.
    Removes very small components (dust).
    """
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image.copy()

    # Invert to have text as foreground (high values)
    binary = cv2.bitwise_not(gray)

    # Find connected components
    num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(binary, connectivity=8)

    # Create an output image
    output = np.zeros_like(binary)

    # Keep components with area >= min_area
    for i in range(1, num_labels):
        if stats[i, cv2.CC_STAT_AREA] >= min_area:
            output[labels == i] = 255

    # Invert back to original orientation (text dark, bg white)
    return cv2.bitwise_not(output)
