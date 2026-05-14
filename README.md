# 🧮 Python Calculator (Tkinter GUI)

## 📌 Project Overview

This project is a *GUI-based calculator* developed using Python’s built-in Tkinter library. The goal was to move from a basic console calculator to a *fully interactive graphical application*, demonstrating understanding of event-driven programming, GUI layout, and structured code design.

---

## 🎯 Objective

* To design a functional calculator with a graphical interface
* To understand Tkinter widgets and layout management
* To implement clean, modular, and readable Python code

---

## 🛠️ Technologies Used

* Python
* Tkinter (GUI Library)
* Visual Studio Code

---

## 🧠 Development Process (Step-by-Step)

### 1️⃣ Creating the Main Window

The first step was to initialize the main application window.

python
root = tk.Tk()
root.title("Python Calculator")
root.geometry("320x420")
root.resizable(False, False)


*Purpose:*

* Tk() creates the window
* title() sets application name
* geometry() defines size
* resizable() prevents layout distortion

---

### 2️⃣ Structuring the Application Using a Class

Instead of writing all code globally, the calculator was structured using a class.

python
class Calculator:
    def __init__(self, root):


*Why this matters:*

* Keeps code organized
* Improves readability
* Makes the application scalable

---

### 3️⃣ Creating the Display Screen

The display is implemented using an Entry widget connected to a StringVar.

python
self.equation = tk.StringVar()

entry = tk.Entry(
    self.root,
    textvariable=self.equation,
    font=("Arial", 18),
    relief="sunken",
    justify="right"
)


*Purpose:*

* StringVar() dynamically updates the display
* Entry() acts as calculator screen
* justify="right" aligns numbers like a real calculator

---

### 4️⃣ Designing the Button Layout

Instead of manually creating each button, a structured list was used.

python
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('+', 1, 3),
]


Then iterated using a loop:

python
for (text, row, col) in buttons:


*Why this approach:*

* Avoids repetitive code
* Makes layout easy to modify
* Demonstrates efficient Python usage

---

### 5️⃣ Handling Button Click Events

Each button is linked to a function using command.

python
if text == "=":
    action = self.evaluate
elif text == "C":
    action = self.clear
elif text == "<==":
    action = self.backspace
else:
    action = lambda x=text: self.press(x)


*Concept:*

* Event-driven programming
* Buttons trigger functions dynamically

---

### 6️⃣ Implementing Core Functions

#### ➤ Input Handling

python
def press(self, value):
    self.expression += str(value)
    self.equation.set(self.expression)


#### ➤ Clear Function

python
def clear(self):
    self.expression = ""
    self.equation.set("")


#### ➤ Backspace Feature

python
def backspace(self):
    self.expression = self.expression[:-1]
    self.equation.set(self.expression)


#### ➤ Evaluation Logic

python
def evaluate(self):
    try:
        result = str(eval(self.expression))
        self.equation.set(result)
        self.expression = result
    except:
        self.equation.set("Error")
        self.expression = ""


---

## ⚠️ Challenges Faced & Solutions

### ❌ 1. NameError: root not defined

*Problem:*
The main window (root) was used before initialization.

*Solution:*
Defined root = tk.Tk() before passing it to the class.

---

### ❌ 2. AttributeError: Missing Functions

*Problem:*
Functions like create_display() and clear() were called but not defined.

*Solution:*
Defined all required methods inside the class with correct indentation.

---

### ❌ 3. Button Click Not Working Properly

*Problem:*
All buttons were behaving the same.

*Solution:*
Used lambda x=text: to correctly pass button values.

---

### ❌ 4. NameError: bg_color not defined

*Problem:*
Used a variable without initializing it.

*Solution:*
Assigned bg_color inside conditions before using it.

---

### ❌ 5. Layout Issues

*Problem:*
Buttons were misaligned and inconsistent.

*Solution:*
Used .grid(row, column) system with structured layout list.

---

### ❌ 6. Overly Broad Exception Handling

*Problem:*
Using except: hides real errors.

*Solution:*
Improved by catching specific exceptions like:

python
except (SyntaxError, ZeroDivisionError):


---

## 🚀 Features Implemented

* Basic arithmetic operations (+, -, *, /)
* Clear button (C)
* Backspace functionality (<==)
* Error handling
* Structured and clean UI

---

## 📸 Output


---

## 🧠 Learning Outcome

* Understanding of GUI development using Tkinter
* Event-driven programming concepts
* Code structuring using classes
* Debugging and error handling

---

## 📌 Conclusion

This project successfully demonstrates how a simple console-based idea can be transformed into a *user-friendly graphical application*. It also highlights the importance of structured coding, debugging, and iterative improvement.
