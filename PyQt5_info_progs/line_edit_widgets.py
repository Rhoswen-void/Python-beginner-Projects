import sys
from PyQt5.QtWidgets import QMainWindow, QApplication, QLineEdit, QLabel, QPushButton

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700,300,700,500)
        self.line_edit = QLineEdit(self)
        self.button1 = QPushButton("Submit", self)
        self.initUI()

    def initUI(self):
        self.line_edit.setGeometry(20, 20, 300, 40)
        self.line_edit.setStyleSheet("font-size: 25px;"
                                     "font-weight: bold;"
                                     "font-family: Comic Sans MS;")

        self.line_edit.setPlaceholderText("Enter your name here") #used to set placeholder text in the lineedit widget
        
        self.button1.setGeometry(320, 20, 100, 40)
        self.button1.setStyleSheet("font-size: 25px;"
                                    "font-weight: bold;"
                                    "font-family: Arial;")

        self.button1.clicked.connect(self.submit)

    def submit(self):
        print(f"You name is: {self.line_edit.text()}")

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()