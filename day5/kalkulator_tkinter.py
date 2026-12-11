from decimal import Decimal
import tkinter as tk


class CalculatorEngine:
    """Stores the state and performs calculations for the calculator."""

    def __init__(self) -> None:
        self.display = "0"
        self.stored_value: Decimal | None = None
        self.pending_operator: str | None = None
        self.start_new_number = True

    def input_digit(self, digit: str) -> str:
        if self.display == "Błąd":
            self.clear()

        if self.start_new_number:
            self.display = digit
            self.start_new_number = False
        elif len(self.display.replace("-", "").replace(".", "")) < 16:
            self.display = digit if self.display == "0" else self.display + digit
        return self.display

    def input_decimal(self) -> str:
        if self.display == "Błąd":
            self.clear()

        if self.start_new_number:
            self.display = "0."
            self.start_new_number = False
        elif "." not in self.display:
            self.display += "."
        return self.display

    def set_operator(self, operator: str) -> str:
        if self.display == "Błąd":
            self.clear()
            return self.display

        if self.pending_operator and not self.start_new_number:
            self._calculate_pending()
            if self.display == "Błąd":
                return self.display
        else:
            self.stored_value = Decimal(self.display)

        self.pending_operator = operator
        self.start_new_number = True
        return self.display

    def calculate(self) -> str:
        if self.pending_operator is None or self.stored_value is None:
            return self.display

        self._calculate_pending()
        if self.display != "Błąd":
            self.pending_operator = None
            self.stored_value = None
            self.start_new_number = True
        return self.display

    def clear(self) -> str:
        self.display = "0"
        self.stored_value = None
        self.pending_operator = None
        self.start_new_number = True
        return self.display

    def backspace(self) -> str:
        if self.display == "Błąd":
            return self.clear()

        if not self.start_new_number:
            self.display = self.display[:-1]
            if self.display in ("", "-"):
                self.display = "0"
        return self.display

    def toggle_sign(self) -> str:
        if self.display != "Błąd" and self.display != "0":
            self.display = self.display[1:] if self.display.startswith("-") else "-" + self.display
        return self.display

    def _calculate_pending(self) -> None:
        left = self.stored_value
        right = Decimal(self.display)
        if left is None or self.pending_operator is None:
            return

        if self.pending_operator == "+":
            result = left + right
        elif self.pending_operator == "-":
            result = left - right
        elif self.pending_operator == "*":
            result = left * right
        elif self.pending_operator == "/":
            if right == 0:
                self._set_error()
                return
            result = left / right
        else:
            raise ValueError(f"Nieznany operator: {self.pending_operator}")

        self.display = self._format_result(result)
        self.stored_value = result

    @staticmethod
    def _format_result(value: Decimal) -> str:
        if value == value.to_integral_value():
            return str(value.to_integral_value())
        return format(value.normalize(), "f")

    def _set_error(self) -> None:
        self.display = "Błąd"
        self.stored_value = None
        self.pending_operator = None
        self.start_new_number = True


class CalculatorApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.engine = CalculatorEngine()
        self.display_var = tk.StringVar(value=self.engine.display)

        root.title("Kalkulator")
        root.resizable(False, False)
        root.columnconfigure(0, weight=1)

        display = tk.Entry(
            root,
            textvariable=self.display_var,
            justify="right",
            font=("Arial", 24),
            state="readonly",
            width=14,
            readonlybackground="white",
        )
        display.grid(row=0, column=0, padx=10, pady=10, sticky="ew")

        buttons = [
            [("C", self.engine.clear), ("⌫", self.engine.backspace), ("±", self.engine.toggle_sign), ("÷", lambda: self.engine.set_operator("/"))],
            [("7", lambda: self.engine.input_digit("7")), ("8", lambda: self.engine.input_digit("8")), ("9", lambda: self.engine.input_digit("9")), ("×", lambda: self.engine.set_operator("*"))],
            [("4", lambda: self.engine.input_digit("4")), ("5", lambda: self.engine.input_digit("5")), ("6", lambda: self.engine.input_digit("6")), ("−", lambda: self.engine.set_operator("-"))],
            [("1", lambda: self.engine.input_digit("1")), ("2", lambda: self.engine.input_digit("2")), ("3", lambda: self.engine.input_digit("3")), ("+", lambda: self.engine.set_operator("+"))],
            [("0", lambda: self.engine.input_digit("0")), (".", self.engine.input_decimal), ("=", self.engine.calculate)],
        ]

        button_frame = tk.Frame(root)
        button_frame.grid(row=1, column=0, padx=10, pady=(0, 10))
        for row_number, row in enumerate(buttons):
            for column_number, (label, action) in enumerate(row):
                button = tk.Button(
                    button_frame,
                    text=label,
                    command=lambda callback=action: self._run(callback),
                    font=("Arial", 16),
                    width=5,
                    height=2,
                )
                button.grid(
                    row=row_number,
                    column=column_number,
                    padx=3,
                    pady=3,
                    sticky="nsew",
                    columnspan=2 if label == "=" else 1,
                )

        for column_number in range(4):
            button_frame.columnconfigure(column_number, weight=1)

        root.bind("<Key>", self._handle_key)

    def _run(self, action) -> None:
        self.display_var.set(action())

    def _handle_key(self, event: tk.Event) -> str | None:
        if event.char in "0123456789" and event.char:
            self._run(lambda: self.engine.input_digit(event.char))
        elif event.char in "+-*/" and event.char:
            self._run(lambda: self.engine.set_operator(event.char))
        elif event.char == "." or event.char == ",":
            self._run(self.engine.input_decimal)
        elif event.keysym in ("Return", "KP_Enter"):
            self._run(self.engine.calculate)
        elif event.keysym == "BackSpace":
            self._run(self.engine.backspace)
        elif event.keysym == "Escape":
            self._run(self.engine.clear)
        else:
            return None
        return "break"


def main() -> None:
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
