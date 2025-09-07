import unittest
import os
from Impression.impression import Document, Text, ImpressionError

class TestImpression(unittest.TestCase):
    def test_extract_content(self):
        # Path to the test Impression file
        test_file = "TEST"

        # Check if the test file exists
        self.assertTrue(os.path.exists(test_file), f"Test file {test_file} not found.")

        # Process the Impression file
        doc = Document(test_file)
        self.addCleanup(doc.file.close)

        # Extract text content
        text_content = []
        for page in doc.chapter_pages:
            for frame in page.frames:
                if hasattr(frame, 'content_ref'):
                    content = doc.content[frame.content_ref]
                    if content.content_type == 'Text':
                        for piece in content.pieces:
                            if isinstance(piece, Text):
                                for item in piece.text:
                                    if isinstance(item, str):
                                        text_content.append(item)

        # Join the extracted text
        extracted_text = "".join(text_content)

        # Verify the extracted text
        self.assertIn("This is a test file", extracted_text)

        # Verify the document title
        self.assertEqual("Untitled", doc.internal_filename.strip())

        # Verify the fonts
        font_names = set()
        for i in range(len(doc.styles)):
            try:
                style = doc.styles[i]
                if hasattr(style, 'font_name'):
                    font_names.add(style.font_name)
            except ImpressionError:
                pass
        
        # Assuming 'Trinity' is a default font
        self.assertIn("Trinity.Medium", font_names)

if __name__ == '__main__':
    unittest.main()