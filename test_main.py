import unittest
from io import StringIO
from contextlib import redirect_stdout
from unittest.mock import patch

from main import (
    create_auto,
    func_5,
    func_17,
    func_24,
    func_28,
    func_32,
    main,
)


class TestMatrix(unittest.TestCase):

    def test_create_auto(self):
        matrix = create_auto(3, 2)

        self.assertEqual(len(matrix), 2)
        self.assertEqual(len(matrix[0]), 3)

        for row in matrix:
            for value in row:
                self.assertTrue(0 <= value <= 100)

    def test_func_5(self):
        with redirect_stdout(StringIO()) as output:
            func_5([[5, 2], [15, 5]])

        self.assertIn("[0][0] = 5", output.getvalue())
        self.assertIn("[1][0] = 15", output.getvalue())
        self.assertIn("[1][1] = 5", output.getvalue())
        self.assertNotIn("[0][1] = 2", output.getvalue())

    def test_func_17(self):
        with redirect_stdout(StringIO()):
            result = func_17([[8, 2], [3, 1]])

        self.assertEqual(result, [[3, 1], [8, 2]])

    def test_func_24(self):
        with redirect_stdout(StringIO()) as output:
            func_24([[1, 10], [4, 3]])

        self.assertIn("Максимальный элемент: 10", output.getvalue())
        self.assertIn("строка 0, столбец 1", output.getvalue())

    def test_func_28(self):
        with redirect_stdout(StringIO()) as output:
            func_28([[5, 2], [15, 5]])

        self.assertIn("[2, 15]", output.getvalue())

    def test_func_32(self):
        with redirect_stdout(StringIO()):
            result = func_32([[4, 3], [1, 8]])

        self.assertEqual(result, [[3]])

    def test_func_32_empty(self):
        with redirect_stdout(StringIO()):
            result = func_32([])

        self.assertEqual(result, [])

    def test_func_32_single_column(self):
        with redirect_stdout(StringIO()):
            result = func_32([[1], [2]])

        self.assertEqual(result, [])

    def test_func_32_single_element(self):
        with redirect_stdout(StringIO()):
            result = func_32([[1]])

        self.assertEqual(result, [])

    def test_menu_empty_matrix(self):
        commands = ["1", "1", "2", "2", "2", "4", "32", "5"]

        with patch("builtins.input", side_effect=commands):
            with redirect_stdout(StringIO()) as output:
                main()

        self.assertIn("Создайте новый массив.", output.getvalue())
        self.assertIn("Выход из программы.", output.getvalue())


if __name__ == "__main__":
    unittest.main()