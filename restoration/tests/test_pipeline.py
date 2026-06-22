import unittest
import os
import fitz
from restoration.main import run_pipeline
from restoration.tests.create_synthetic_image import create_synthetic_pdf
from restoration.config import INPUT_DIR, OUTPUT_DIR

class TestPipeline(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        os.makedirs(INPUT_DIR, exist_ok=True)
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        cls.test_pdf = os.path.join(INPUT_DIR, "test_pipeline.pdf")
        create_synthetic_pdf(cls.test_pdf)

    def test_full_pipeline(self):
        run_pipeline(self.test_pdf)

        output_pdf = os.path.join(OUTPUT_DIR, "restored_test_pipeline.pdf")
        self.assertTrue(os.path.exists(output_pdf), "Output PDF should exist")

        # Check page count (1 spread should become 2 pages)
        doc = fitz.open(output_pdf)
        self.assertEqual(len(doc), 2, "Should have 2 pages after split")

        # Check if audit log exists
        self.assertTrue(os.path.exists("audit_log.csv"), "Audit log should exist")

        doc.close()

if __name__ == "__main__":
    unittest.main()
