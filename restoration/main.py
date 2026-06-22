import os
import sys
from tqdm import tqdm
from restoration.config import INPUT_DIR, OUTPUT_DIR
from restoration.pipeline.logger import PipelineLogger
from restoration.pipeline.ingest import ingest_pdf
from restoration.pipeline.page_split import split_pages
from restoration.pipeline.orientation import correct_orientation
from restoration.pipeline.background_normalize import normalize_background
from restoration.pipeline.deskew import deskew
from restoration.pipeline.cleanup import cleanup_noise
from restoration.pipeline.framing import frame_page
from restoration.pipeline.page_number import add_page_number
from restoration.pipeline.qc import is_blank, verify_output
from restoration.pipeline.output import compile_pdf

def run_pipeline(pdf_path: str):
    logger = PipelineLogger()
    filename = os.path.basename(pdf_path)
    output_path = os.path.join(OUTPUT_DIR, f"restored_{filename}")

    print(f"Processing {filename}...")

    # 1. Ingest
    try:
        raw_pages = ingest_pdf(pdf_path)
        logger.log(0, "Ingest", f"Extracted {len(raw_pages)} pages", "pass")
    except Exception as e:
        logger.log(0, "Ingest", str(e), "fail")
        return

    all_restored_pages = []

    # We need to track global page number for multi-spread PDFs
    global_page_num = 1

    for i, raw_img in enumerate(tqdm(raw_pages, desc="Stages")):
        # 2. Page Split
        split_imgs = split_pages(raw_img)
        logger.log(i+1, "Page Split", f"Split into {len(split_imgs)} pages", "pass")

        for img in split_imgs:
            try:
                # 3. Orientation
                img = correct_orientation(img)
                logger.log(global_page_num, "Orientation", "OSD correction applied", "pass")

                # 4. Background Normalization
                img = normalize_background(img)
                logger.log(global_page_num, "Background Normalization", "Two-pass normalization applied", "pass")

                # 5. Deskew
                img = deskew(img)
                logger.log(global_page_num, "Deskew", "Projection-profile deskew applied", "pass")

                # 6. Cleanup
                img = cleanup_noise(img)
                logger.log(global_page_num, "Cleanup", "Noise removal applied", "pass")

                # 7. Framing
                img = frame_page(img)
                logger.log(global_page_num, "Framing", "A4 framing applied", "pass")

                # 8. QC (Blank detection)
                if is_blank(img):
                    logger.log(global_page_num, "QC", "Blank page detected", "fail")
                else:
                    logger.log(global_page_num, "QC", "Page verified", "pass")

                # 9. Page Numbering
                img = add_page_number(img, global_page_num)
                logger.log(global_page_num, "Page Numbering", f"Added [ {global_page_num} ]", "pass")

                all_restored_pages.append(img)
                global_page_num += 1

            except Exception as e:
                logger.log(global_page_num, "Pipeline", str(e), "fail")
                global_page_num += 1

    # 10. Output
    try:
        compile_pdf(all_restored_pages, output_path)
        logger.log(0, "Output", f"Saved to {output_path}", "pass")

        # Final QC
        if verify_output(len(all_restored_pages), output_path):
             logger.log(0, "Final QC", "Page count and file integrity verified", "pass")
        else:
             logger.log(0, "Final QC", "Verification failed", "fail")

    except Exception as e:
        logger.log(0, "Output", str(e), "fail")

    print(f"Done. Restored PDF: {output_path}")

if __name__ == "__main__":
    if not os.path.exists(INPUT_DIR):
        os.makedirs(INPUT_DIR)
        print(f"Please put input PDFs in the '{INPUT_DIR}' directory and run again.")
        sys.exit(0)

    pdfs = [f for f in os.listdir(INPUT_DIR) if f.lower().endswith(".pdf")]
    if not pdfs:
        print(f"No PDF files found in '{INPUT_DIR}'.")
        sys.exit(0)

    for pdf in pdfs:
        run_pipeline(os.path.join(INPUT_DIR, pdf))
