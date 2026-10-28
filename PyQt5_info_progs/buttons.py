import sys
from PyQt5.QtWidgets import QMainWindow, QApplication, QPushButton, QLabel

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.button = QPushButton("CLICK ME!",self)
        self.label = QLabel("Hello",self)
        self.setGeometry(700,300,500,500)
        self.initUI()

    def initUI(self):
        self.button.setGeometry(150,200,200,100)
        self.button.setStyleSheet("font-size: 30px;")
        self.button.clicked.connect(self.on_click)
        
        self.label.setGeometry(0,0,500,100)
        self.label.setStyleSheet("font-size: 25px")
        self.label.setScaledContents(True)

    def on_click(self):
        self.label.setText("Goodbye, It was nice meeting you")
        #self.button.setText("Clicked!") -> Changes the text on the button to Clicked
        #self.button.setDisabled() -> Disables the button after one Click

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()