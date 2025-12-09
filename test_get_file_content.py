from functions.get_file_content import get_file_content
import unittest
class TestGetFileContent(unittest.TestCase):
    def test_lorem_truncation(self):
        content = get_file_content("calculator", "lorem.txt")
        # What should you assert about:



        # - the length of content (given MAX_CHARS)?
        self.assertTrue(len(content) > 10000)

        # - the presence of the truncation message at the end?
        self.assertTrue(
            content.endswith('[...File "lorem.txt" truncated at 10000 characters]')
        )
        # Use self.assertEqual / self.assertTrue, etc.


    def test_calculator_main(self):
        content = get_file_content("calculator", "main.py")
        print(content)

    def test_calculator_pkg_file(self):
        content = get_file_content("calculator", "pkg/calculator.py")
        print(content)

    def test_calculator_error_file(self):
        content = get_file_content("calculator", "/bin/cat")
        print(content)


    def test_calculator_not_exist_file(self):
        content = get_file_content("calculator", "pkg/does_not_exist.py")
        print(content)

if __name__ == '__main__':
    unittest.main()