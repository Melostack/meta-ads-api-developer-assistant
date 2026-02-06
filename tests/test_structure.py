import unittest
import os

class TestMetaAssistantStructure(unittest.TestCase):
    def test_directories_exist(self):
        base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        expected_dirs = ['examples', 'skills', 'saved_code', 'saved_csv']
        for d in expected_dirs:
            self.assertTrue(os.path.isdir(os.path.join(base_path, d)), f"Directory {d} is missing")

    def test_core_files_exist(self):
        base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        expected_files = ['README.md', 'GEMINI.md', 'gemini-extension.json', 'setup.sh']
        for f in expected_files:
            self.assertTrue(os.path.isfile(os.path.join(base_path, f)), f"File {f} is missing")

if __name__ == '__main__':
    unittest.main()
