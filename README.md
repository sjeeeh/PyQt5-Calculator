# 🧮 PyQt5 Calculator

A modern desktop calculator built with **Python** and **PyQt5**. The application features a clean dark-themed interface, calculation history, basic arithmetic operations, square root, exponentiation, parentheses support, and a responsive GUI.

---

## 📸 Preview

> *(Add a screenshot of the calculator here.)*

---

## ✨ Features

- Basic arithmetic operations
  - Addition (+)
  - Subtraction (-)
  - Multiplication (*)
  - Division (/)

- Advanced operations
  - Square Root (√)
  - Exponentiation (^)
  - Parentheses support

- Calculation history
- Backspace (⌫)
- Smart Clear button
  - **C** clears the current expression
  - **AC** clears both the display and history
- Modern dark-themed user interface
- Hover effects on buttons

---

## 🛠️ Built With

- Python 3
- PyQt5
- math module

---

## 📁 Project Structure

```
PyQt5_Calculator/
│
├── calculator.py
├── README.md
├── requirements.txt
└── screenshots/
    └── preview.png
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/PyQt5_Calculator.git
```

### 2. Navigate to the project folder

```bash
cd PyQt5_Calculator
```

### 3. Install the required package

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
python calculator.py
```

---

## 📚 What I Learned

This project helped me understand:

- Building desktop GUI applications with PyQt5
- Working with layouts (`QVBoxLayout`, `QGridLayout`)
- Event handling using signals and slots
- Styling widgets with Qt Style Sheets (QSS)
- Using lambda functions with button events
- Managing user input and expressions
- Maintaining calculation history
- Implementing calculator logic using Python

---

## 🔮 Future Improvements

- Scientific calculator mode
- Keyboard input support
- Memory functions (M+, M-, MR, MC)
- Percentage (%)
- Trigonometric functions
- Logarithmic functions
- Theme switch (Dark/Light)
- Calculation history export

---

## ⚠️ Note

This calculator currently evaluates expressions using Python's built-in `eval()` function. While suitable for learning and personal projects, `eval()` should not be used to execute untrusted user input in production applications.
