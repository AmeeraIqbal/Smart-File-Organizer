
import unittest
import tempfile
import io

from pathlib import Path
from contextlib import redirect_stdout

from main import get_category, organize_files


class TestFileOrganizer(unittest.TestCase):

    def test_image_category(self):

        self.assertEqual(
            get_category(".jpg"),
            "Images"
        )

    def test_document_category(self):

        self.assertEqual(
            get_category(".pdf"),
            "Documents"
        )

    def test_unknown_category(self):

        self.assertEqual(
            get_category(".xyz"),
            "Others"
        )

    def test_uppercase_extension(self):

        self.assertEqual(
            get_category(".JPG"),
            "Images"
        )

    def test_file_movement(self):

        with tempfile.TemporaryDirectory() as temp:

            folder = Path(temp)

            sample = folder / "photo.jpg"
            sample.write_text("sample image")

            with redirect_stdout(io.StringIO()):

                result = organize_files(folder)

            self.assertEqual(result, 0)

            self.assertTrue(
                (folder / "Images" / "photo.jpg").exists()
            )

            self.assertFalse(sample.exists())

    def test_dry_run(self):

        with tempfile.TemporaryDirectory() as temp:

            folder = Path(temp)

            sample = folder / "notes.txt"
            sample.write_text("sample notes")

            with redirect_stdout(io.StringIO()):

                result = organize_files(
                    folder,
                    dry_run=True
                )

            self.assertEqual(result, 0)

            self.assertTrue(sample.exists())

            self.assertFalse(
                (folder / "Documents").exists()
            )

    def test_duplicate_protection(self):

        with tempfile.TemporaryDirectory() as temp:

            folder = Path(temp)

            source = folder / "photo.jpg"
            source.write_text("new file")

            destination = folder / "Images"
            destination.mkdir()

            existing = destination / "photo.jpg"
            existing.write_text("old file")

            with redirect_stdout(io.StringIO()):

                result = organize_files(folder)

            self.assertEqual(result, 0)

            self.assertTrue(source.exists())

            self.assertEqual(
                existing.read_text(),
                "old file"
            )

    def test_invalid_folder(self):

        with tempfile.TemporaryDirectory() as temp:

            invalid = Path(temp) / "missing"

            with redirect_stdout(io.StringIO()):

                result = organize_files(invalid)

            self.assertEqual(result, 2)


if __name__ == "__main__":

    unittest.main()
