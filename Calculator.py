import sys
import math
from PyQt5.QtWidgets import (
    QApplication, QWidget, QHBoxLayout, QVBoxLayout, QGridLayout,
    QPushButton, QLineEdit, QTextEdit
)
from PyQt5.QtCore import Qt

class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculator")
        self.setGeometry(100, 100, 350, 500)
        self.setStyleSheet("background-color: #1e1e1e; color: white;")
        
        self.initUI()

    def initUI(self):
        layout = QVBoxLayout()

        # History
        self.history = QTextEdit()
        self.history.setReadOnly(True)
        self.history.setStyleSheet("font-size: 15px; padding: 7px; background:#1e1e1e; border:none;")
        self.history.setAlignment(Qt.AlignBottom | Qt.AlignRight)
        layout.addWidget(self.history)

        # Display
        self.display = QLineEdit()
        self.display.setStyleSheet("font-size: 24px; padding: 10px; background:#1e1e1e; border:none;")
        self.display.setAlignment(Qt.AlignRight)
        layout.addWidget(self.display)

        
# ⌫
        # Buttons
        grid = QGridLayout()
        buttons = [
            ('^', '√', '/', ')'),
            ('7', '8', '9', '*'),
            ('4', '5', '6', '-'),
            ('1', '2', '3', '+'),
            ('.', '0')
        ]

        # Extra buttons
        self.clr_btn=QPushButton("AC")
        back_btn=QPushButton("⌫")
        para_op_btn=QPushButton("(")
        self.clr_btn.setStyleSheet("font-size:18px; padding:15px; background:#333;")
        back_btn.setStyleSheet("font-size:18px; padding:15px; background:#333;")
        para_op_btn.setStyleSheet("font-size:18px; padding:15px; background:#333;")
        self.clr_btn.setStyleSheet("""
                        QPushButton {
                            font-size: 18px;
                            padding:15px;
                            background-color: #0a0;
                            border-radius: 20px;
                        }
                        QPushButton:hover {
                            background-color: #0c0;
                        }
                    """)
        back_btn.setStyleSheet("""
                        QPushButton {
                            font-size: 18px;
                            padding:15px;
                            background-color: #e00;
                            border-radius: 20px;
                        }
                        QPushButton:hover {
                            background-color: #f00;
                        }
                    """)
        para_op_btn.setStyleSheet("""
                        QPushButton {
                            font-size: 18px;
                            padding:15px;
                            background-color: #333;
                            border-radius: 20px;
                        }
                        QPushButton:hover {
                            background-color: #555;
                        }
                    """)

        self.clr_btn.clicked.connect(self.handle_clear)
        back_btn.clicked.connect(lambda _, x="⌫": self.handle_input(x))
        para_op_btn.clicked.connect(lambda _, x="(": self.handle_input(x))

        grid.addWidget(self.clr_btn, 0, 0, 1, 2)
        grid.addWidget(back_btn, 0, 2)
        grid.addWidget(para_op_btn, 0, 3)

        for row, values in enumerate(buttons):
            for col, val in enumerate(values):
                btn = QPushButton(val)
                btn.setStyleSheet("""
                        QPushButton {
                            font-size: 18px;
                            padding:15px;
                            background-color: #333;
                            border-radius: 20px;
                        }
                        QPushButton:hover {
                            background-color: #555;
                        }
                    """)
                # btn.setStyleSheet("font-size:18px; padding:15px; background:#333;")
                btn.clicked.connect(lambda _, x=val: self.handle_input(x))
                grid.addWidget(btn, row+1, col)

        equal_btn=QPushButton("=")
        equal_btn.setStyleSheet("""
                        QPushButton {
                            font-size: 18px;
                            padding:15px;
                            background-color: #00e;
                            border-radius: 20px;
                        }
                        QPushButton:hover {
                            background-color: #00f;
                        }
                    """)
        equal_btn.clicked.connect(lambda _, x="=": self.handle_input(x))
        grid.addWidget(equal_btn, 5, 2, 1, 2)
        

        layout.addLayout(grid)
        self.setLayout(layout)

    def handle_clear(self):
        if self.clr_btn.text() == 'C':
            self.display.clear()
            self.clr_btn.setText("AC")
        elif self.clr_btn.text() == 'AC':
            self.display.clear()
            self.history.clear()

    def handle_input(self, value):
        self.clr_btn.setText("C")
        if value == '=':
            self.calculate()
        elif value == '√':
            try:
                val = float(self.display.text())
                self.display.setText(str(math.sqrt(val)))
            except:
                self.display.setText("Error")
        elif value == '⌫':
            current = self.display.text()
            if current:
                self.display.setText(current[:-1])
            if not self.display.text():
                self.clr_btn.setText("AC")
        elif value == '^':
            try:
                self.display.setText(self.display.text() + "**")
            except:
                self.display.setText("Error")
        else:
            self.display.setText(self.display.text() + value)

    def calculate(self):
        try:
            expr = self.display.text()
            result = eval(expr)
            self.history.append(f"{expr} = {result}")
            self.display.setText(str(result))
        except:
            self.display.setText("Error")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    calc = Calculator()
    calc.show()
    sys.exit(app.exec_())