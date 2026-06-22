import numpy as np
from typing import List

def split_pages(image: np.ndarray) -> List[np.ndarray]:
    """
    If width > height, split into left/right single pages.
    """
    h, w = image.shape[:2]
    if w > h:
        mid = w // 2
        left = image[:, :mid]
        right = image[:, mid:]
        return [left, right]
    else:
        return [image]
