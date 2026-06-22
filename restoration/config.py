import os

# DPI and Dimensions
DPI = 300
A4_WIDTH_PX = 2480
A4_HEIGHT_PX = 3508
MARGIN_MM = 15
MARGIN_PX = int((MARGIN_MM / 25.4) * DPI)

# Paths
INPUT_DIR = "input"
OUTPUT_DIR = "output"
LOG_FILE = "audit_log.csv"

# Background Normalization Kernels
BG_NORM_KERNEL_LARGE = 200
BG_NORM_KERNEL_SMALL = 60

# Ensure directories exist
os.makedirs(INPUT_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)
