import unittest

from kalkulator_tkinter import CalculatorEngine


class CalculatorEngineTests(unittest.TestCase):
    def test_addition(self):
        calculator = CalculatorEngine()
        calculator.input_digit("2")
        calculator.set_operator("+")
        calculator.input_digit("3")

        self.assertEqual(calculator.calculate(), "5")

    def test_chained_operations_are_calculated_in_order(self):
        calculator = CalculatorEngine()
        calculator.input_digit("2")
        calculator.set_operator("+")
        calculator.input_digit("3")
        calculator.set_operator("*")
        calculator.input_digit("4")

        self.assertEqual(calculator.calculate(), "20")

    def test_decimal_division(self):
        calculator = CalculatorEngine()
        calculator.input_digit("1")
        calculator.set_operator("/")
        calculator.input_digit("4")

        self.assertEqual(calculator.calculate(), "0.25")

    def test_division_by_zero_shows_error_and_can_recover(self):
        calculator = CalculatorEngine()
        calculator.input_digit("5")
        calculator.set_operator("/")
        calculator.input_digit("0")

        self.assertEqual(calculator.calculate(), "Błąd")
        self.assertEqual(calculator.input_digit("7"), "7")


if __name__ == "__main__":
    unittest.main()
