from PySide6.QtWidgets import QMainWindow, QApplication
import sys

class Application(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Collatz Calculator")
        self.setGeometry(300, 200, 1400, 800)

def main():
    app = QApplication(sys.argv)
    window = Application()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()

        