#Introduction to PyQt5
import os
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow

from PyQt5.QtGui import QIcon

script_dir = os.path.dirname(os.path.abspath(__file__))
icon_path = os.path.join(script_dir, "nebula.png")


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My first cool GUI")
        self.setGeometry(700,300,700,500)
        self.setWindowIcon(QIcon(icon_path))

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()