import unittest
from functions.write_file import write_file

class TestWriteFile(unittest.TestCase):
    def setUp(self):
        pass

    def test_successful_write(self):
        content = "wait, this isn't lorem ipsum"
        result = write_file("calculator", "lorem.txt", content)
        print(result)
        self.assertEqual(result, f'Successfully wrote to "lorem.txt" ({len(content)} characters written)')

    def test_new_file_write(self):
        content = "lorem ipsum dolor sit amet"
        result = write_file("calculator", "pkg/morelorem.txt", content)
        print(result)
        self.assertEqual(result, f'Successfully wrote to "pkg/morelorem.txt" ({len(content)} characters written)')

    def test_out_of_bounds(self):
        result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
        print(result)
        self.assertEqual(result, 'Error: Cannot read "/tmp/temp.txt" as it is outside the permitted working directory')

if __name__ == '__main__':
    unittest.main()