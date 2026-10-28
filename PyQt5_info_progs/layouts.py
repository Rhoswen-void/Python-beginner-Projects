import sys
from PyQt5.QtWidgets import QMainWindow,QApplication,QLabel,QWidget,QVBoxLayout,QHBoxLayout,QGridLayout

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setGeometry(700,300,500,500)
        self.initUI()

    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        label1 = QLabel("#1",self)
        label2 = QLabel("#2",self)
        label3 = QLabel("#3",self)
        label4 = QLabel("#4",self)

        label1.setStyleSheet("background-color: Red")
        label2.setStyleSheet("background-color: Orange")
        label3.setStyleSheet("background-color: Yellow")
        label4.setStyleSheet("background-color: Cyan")

        grid = QGridLayout()

        grid.addWidget(label1,0,0)
        grid.addWidget(label2,0,1)
        grid.addWidget(label3,1,0)
        grid.addWidget(label4,1,1)

        central_widget.setLayout(grid)
        



def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())#Runs the main window till the exit button is pressed


if __name__ == "__main__":
    main()