from PySide6.QtWidgets import QMainWindow, QApplication, QWidget, QHBoxLayout, QVBoxLayout, QLabel, QLineEdit
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from collatz_functions import Collatz
import sys

class Application(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Collatz Calculator")
        self.setGeometry(200, 100, 1200, 750)
        self.setup_ui()
    
    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        self.principal_graph = GraphWidget()

        content = QHBoxLayout()
        content.addWidget(QLabel("Input:"))
        self.input_number = QLineEdit()
        self.input_number.setPlaceholderText("Input a positive number and press enter")
        content.addWidget(self.input_number)
        self.number_get = self.input_number.returnPressed.connect(self.get_number)

        main_layout.addWidget(self.principal_graph)
        main_layout.addLayout(content)

        central_widget.setLayout(main_layout)
    
    def get_number(self):
        try:
            self.number = int(self.input_number.text())
            self.update_graph()
        except ValueError:
            print("The text entered is not a valid number")
    
    def update_graph(self):
        self.principal_graph.axes.clear()
        if self.input_number.text() != "":
            sequence_collatz = Collatz(self.number)
            x = range(1, sequence_collatz.length_path_collatz() + 1)
            y = sequence_collatz.path_collatz()
            self.principal_graph.axes.plot(x, y, marker = "o")
            for i, j in zip(x, y):
                self.principal_graph.axes.annotate(j, (i, j))
            self.principal_graph.axes.set_xlabel("Length")
            self.principal_graph.axes.set_ylabel("Values")
            self.principal_graph.axes.set_title("Collatz sequence graphic line")
        self.principal_graph.draw()

class GraphWidget(FigureCanvasQTAgg):
    def __init__(self, parent = None):
        fig = Figure(figsize=(8, 6))
        self.axes = fig.add_subplot(111)
        super().__init__(fig)
        self.setParent(parent)

def main():
    app = QApplication(sys.argv)
    window = Application()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()      