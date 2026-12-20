import unittest
from functions.get_file_content import get_file_content
from config import MAX_CHARS

class TestGetContent(unittest.TestCase):
    def setUp(self):
        pass

    def test_file_truncation(self):
        result = get_file_content('calculator', 'lorem.txt')
        print(f"lorem.txt length: {len(result)}")
        print(f"lorem.txt truncated: {'truncated' in result}")
        self.assertIn(f'truncated at {MAX_CHARS} characters', result)

    def test_full_file_capture(self):
        result = get_file_content('calculator', 'main.py')
        print(result)
        self.assertNotIn(f'truncated at {MAX_CHARS} characters', result)

        result = get_file_content('calculator', 'pkg/calculator.py')
        print(result)
        self.assertNotIn(f'truncated at {MAX_CHARS} characters', result)

    def test_outside_wkdir(self):
        result = get_file_content('calculator', '/bin/cat')
        print(result)
        self.assertEqual(result, f'Error: Cannot read "/bin/cat" as it is outside the permitted working directory')

    def test_nonexistent_file(self):
        result = get_file_content('calculator', 'pkg/does_not_exist.py')
        print(result)
        self.assertEqual(result, f'Error: File not found or is not a regular file: "pkg/does_not_exist.py"')

if __name__ == '__main__':
    unittest.main()