#Creating GUI first
import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Calculator")
        self.root.geometry("320x420")
        self.root.resizable(False, False)

        self.expression = ""
        self.equation = tk.StringVar()

        self.create_display()
        self.create_buttons()


    # Creating Display
    def create_display(self):
        entry = tk.Entry(
            self.root,
            textvariable=self.equation,
            font=("Arial", 18),
            bd=5,
            relief="sunken",
            justify="right"
        )
        entry.grid(row=0, column=0, columnspan=4, pady=10)

    # Defining Buttons
    def create_buttons(self):
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('+', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('-', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('*', 3, 3),
            ('C', 4, 0), ('<==', 4, 1), ('0', 4, 2), ('/', 4, 3),
            ('=', 5, 3)
        ]

        for (text, row, col) in buttons:
            if text == "=":
                action = self.evaluate
            elif text == "C":
                action = self.clear
            elif text == "<==":
                action = self.backspace
            else:
                action = lambda x=text: self.press(x)

            button = tk.Button(
                self.root,
                text=text,
                padx=20,
                pady=20,
                font=("Arial", 12),
                command=action
            )
            button.grid(row=row, column=col, padx=2, pady=2)

    #Press function leading to evaluation
    def press(self, value):
        if self.expression and value in "+-*/" and self.expression[-1] in "+-*/":
            return
        self.expression += str(value)
        self.equation.set(self.expression)

    #Clear Function
    def clear(self):
        self.expression = ""
        self.equation.set("")

    #Backspace function
    def backspace(self):
        self.expression = self.expression[:-1]
        self.equation.set(self.expression)

    #main function that will actually make a calculator, calculator
    def evaluate(self):
        try:
            result = str(eval(self.expression))
            self.equation.set(result)
            self.expression = result
        except (SyntaxError, ZeroDivisionError, NameError):
            self.equation.set("Error")
            self.expression = ""


# This will run the whole calculator
if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()
