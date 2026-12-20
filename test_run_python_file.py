import unittest
from functions.run_python_file import run_python_file

class TestRunPythonFile(unittest.TestCase):
    def setUp(self):
        pass

    def test_calculator_file(self):
        result = run_python_file("calculator", "main.py")
        print(result)
        self.assertTrue('STDOUT' in result)
        self.assertTrue('Calculator App' in result)
        self.assertTrue('Usage: python main.py "<expression>"' in result)
        self.assertTrue('Example: python main.py "3 + 5"' in result)

    def test_calculator_calc(self):
        result = run_python_file("calculator", "main.py", ["3 + 5"])
        print(result)
        self.assertTrue('STDOUT' in result)
        self.assertTrue('"expression": "3 + 5"' in result)
        self.assertTrue('"result": 8' in result)

    def test_calculator_tests(self):
        result = run_python_file("calculator", "tests.py")
        print(result)
        self.assertTrue('Ran 9 tests' in result)
        self.assertTrue('.........' in result)
        self.assertTrue('OK' in result)

    def test_outside_wkdir(self):
        result = run_python_file("calculator", "../main.py")
        print(result)
        self.assertTrue('Error: Cannot execute "../main.py" as it is outside the permitted working directory' in result)

    def test_nonexistent_file(self):
        result = run_python_file("calculator", "nonexistent.py")
        print(result)
        self.assertTrue('Error: "nonexistent.py" does not exist or is not a regular file' in result)

    def test_non_python_file(self):
        result = run_python_file("calculator", "lorem.txt")
        print(result)
        self.assertTrue('Error: "lorem.txt" is not a Python file' in result)


if __name__ == '__main__':
    unittest.main()