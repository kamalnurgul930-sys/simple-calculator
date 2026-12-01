import tkinter as tk


class CalculatorApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Графикалық калькулятор")
        self.root.geometry("320x420")
        self.root.resizable(False, False)

        self.expression = ""

        self.display_var = tk.StringVar(value="0")
        display = tk.Entry(
            root,
            textvariable=self.display_var,
            font=("Arial", 22),
            justify="right",
            bd=10,
            relief=tk.FLAT,
            state="readonly",
        )
        display.pack(fill=tk.BOTH, padx=10, pady=12, ipady=10)

        buttons = [
            ["C", "/", "*", "-"],
            ["7", "8", "9", "+"],
            ["4", "5", "6", "="],
            ["1", "2", "3", "."],
            ["0"],
        ]

        grid_frame = tk.Frame(root)
        grid_frame.pack(expand=True, fill=tk.BOTH, padx=10, pady=(0, 10))

        for row_idx, row in enumerate(buttons):
            grid_frame.rowconfigure(row_idx, weight=1)
            for col_idx, label in enumerate(row):
                grid_frame.columnconfigure(col_idx, weight=1)
                btn = tk.Button(
                    grid_frame,
                    text=label,
                    font=("Arial", 16),
                    command=lambda val=label: self.on_button_click(val),
                )
                if label == "0" and len(row) == 1:
                    btn.grid(row=row_idx, column=0, columnspan=4, sticky="nsew", padx=2, pady=2)
                else:
                    btn.grid(row=row_idx, column=col_idx, sticky="nsew", padx=2, pady=2)

    def on_button_click(self, value: str) -> None:
        if value == "C":
            self.expression = ""
            self.display_var.set("0")
            return

        if value == "=":
            self.calculate()
            return

        if value == ".":
            last_token = self._current_number_token()
            if "." in last_token:
                return
            if not last_token:
                self.expression += "0."
            else:
                self.expression += "."
            self.display_var.set(self.expression)
            return

        if value in "+-*/":
            if not self.expression:
                if value == "-":
                    self.expression = "-"
                    self.display_var.set(self.expression)
                return
            if self.expression[-1] in "+-*/.":
                self.expression = self.expression[:-1] + value
            else:
                self.expression += value
            self.display_var.set(self.expression)
            return

        self.expression += value
        self.display_var.set(self.expression)

    def _current_number_token(self) -> str:
        idx = len(self.expression) - 1
        while idx >= 0 and self.expression[idx] not in "+-*/":
            idx -= 1
        return self.expression[idx + 1 :]

    def calculate(self) -> None:
        if not self.expression or self.expression[-1] in "+-*/.":
            return
        try:
            result = eval(self.expression, {"__builtins__": None}, {})
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            else:
                result = round(result, 10)
            self.expression = str(result)
            self.display_var.set(self.expression)
        except ZeroDivisionError:
            self.expression = ""
            self.display_var.set("0-ге бөлуге болмайды")
        except Exception:
            self.expression = ""
            self.display_var.set("Қате")


if __name__ == "__main__":
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()