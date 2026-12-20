import unittest
from functions.get_files_info import get_files_info

class TestGetFiles(unittest.TestCase):
    def setUp(self):
        pass

    def test_happy_path(self):
        result = get_files_info("calculator", 'pkg')
        print(result)
        self.assertIn('Result for \'pkg\' directory:', result)
        self.assertIn('calculator.py', result)
        self.assertIn('render.py', result)

    def test_same_dir(self):
        result = get_files_info("calculator", '.')
        print(result)
        self.assertIn('Result for current directory:', result)
        self.assertIn('main.py', result)
        self.assertIn('tests.py', result)
        self.assertIn('pkg', result)

    def test_incorrect_subdir(self):
        result = get_files_info("calculator", '/bin')
        print(result)
        self.assertEqual(result, 'Result for \'/bin\' directory:\n    Error: Cannot list "/bin" as it is outside the permitted working directory')

    def test_parent_dir(self):
        result = get_files_info("calculator", '../')
        print(result)
        self.assertEqual(result, 'Result for \'../\' directory:\n    Error: Cannot list "../" as it is outside the permitted working directory')

    # def test_incorrect_dir(self):
    #     result = get_files_info("calculator", 'main.py')
    #     print(result)
    #     self.assertEqual(result, 'Result for \'main.py\' directory:\n    Error: "main.py" is not a directory')


if __name__ == '__main__':
    unittest.main()