# Archival Book Restoration Pipeline

This pipeline restores scanned archival books in Devanagari script. It handles double-page spreads, corrects orientation, removes stains/bleed-through, deskews, frames pages to A4, and adds page numbers.

## Prerequisites

1.  **Python 3.11** must be installed.
2.  **Tesseract OCR** must be installed on your system with OSD (Orientation and Script Detection) data.

## Installation

1.  Open a terminal or command prompt.
2.  Navigate to the project directory.
3.  Install the required Python libraries:
    ```bash
    pip install -r requirements.txt
    ```

## How to Run

1.  Place your scanned PDF files in the `input` folder.
2.  Run the pipeline as a module from the root directory:
    ```bash
    python3 -m restoration.main
    ```
3.  The restored PDFs will appear in the `output` folder.
4.  An `audit_log.csv` file will be created/updated with details of every operation performed on every page.

## Project Structure

- `restoration/config.py`: Settings like DPI and margins.
- `restoration/main.py`: The main program that runs the restoration.
- `restoration/pipeline/`: Contains the individual steps of the restoration process.
- `restoration/tests/`: Contains tests to ensure the pipeline is working correctly.
- `input/`: Put your PDFs here.
- `output/`: Restored PDFs appear here.
- `audit_log.csv`: A record of all processing steps.
