import os
import tempfile
import unittest
from pathlib import Path
from zipfile import ZIP_STORED, ZipFile

from ZIPBOOM import MAX_TEST_FILE_SIZE_BYTES, create_test_archive


class CreateTestArchiveTests(unittest.TestCase):
    def test_creates_a_stored_archive_with_requested_size(self):
        with tempfile.TemporaryDirectory() as directory:
            previous_directory = os.getcwd()
            try:
                os.chdir(directory)
                archive_path = create_test_archive("sample", 1234)
                with ZipFile(archive_path) as archive:
                    info = archive.getinfo("test-data.bin")
                    self.assertEqual(info.file_size, 1234)
                    self.assertEqual(info.compress_type, ZIP_STORED)
                    self.assertEqual(len(archive.read(info)), 1234)
            finally:
                os.chdir(previous_directory)

    def test_rejects_sizes_above_the_configured_limit(self):
        with self.assertRaises(ValueError):
            create_test_archive("too-large", MAX_TEST_FILE_SIZE_BYTES + 1)

    def test_rejects_path_names(self):
        with self.assertRaises(ValueError):
            create_test_archive("../outside", 1)


if __name__ == "__main__":
    unittest.main()
