import sys
from PyQt5.QtWidgets import QMainWindow, QApplication, QCheckBox, QLabel
from PyQt5.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.checkbox = QCheckBox("Do you like ice-cream?", self)
        self.setGeometry(700,300,700,700)
        self.initUI()

    def initUI(self):
        self.checkbox.setGeometry(10,10,300,150)
        self.setStyleSheet("font-size: 25px;"
                           "font-family: Arial;")

        self.checkbox.setChecked(False)
        self.checkbox.stateChanged.connect(self.checkbox_changed)

    def checkbox_changed(self, state):
        if state == Qt.Checked:
            print("You like ice-cream")
        else:
            print("You don't like ice-cream")

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()