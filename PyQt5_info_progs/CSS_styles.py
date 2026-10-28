#Python setStyleSheet()
import sys
from PyQt5.QtWidgets import QMainWindow, QApplication, QWidget, QPushButton, QVBoxLayout, QLabel, QHBoxLayout, QLineEdit

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt5 CSS Styles")
        self.button1 = QPushButton("#1",self)
        self.button2 = QPushButton("#2",self)
        self.button3 = QPushButton("#3",self)
        self.initUI()

    def initUI(self):
        centra_widget = QWidget()
        self.setCentralWidget(centra_widget)
        hbox = QHBoxLayout()
        hbox.addWidget(self.button1)
        hbox.addWidget(self.button2)
        hbox.addWidget(self.button3)
        centra_widget.setLayout(hbox)

        self.button1.setObjectName("b1")
        self.button2.setObjectName("b2")
        self.button3.setObjectName("b3")

        self.setStyleSheet("""
                QPushButton{
                    font-size: 30px;
                    font-weight: bold;
                    font-family: Arial;
                    padding: 15px 75px;
                    border-radius: 10px;
                    border: 2px solid black;
                    margin: 10px; 
                }
                QPushButton#b1{
                    background-color: hsl(0, 100%, 50%);
                }
                QPushButton#b2{
                    background-color: hsl(39, 100%, 50%);
                }
                QPushButton#b3{
                    background-color: hsl(60, 100%, 50%);
                }
                QPushButton#b1:hover{
                    background-color: hsl(0, 100%, 75%);
                }
                QPushButton#b2:hover{
                    background-color: hsl(39, 100%, 75%);
                }
                QPushButton#b3:hover{
                    background-color: hsl(60, 100%, 75%);
                }
                """)


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()