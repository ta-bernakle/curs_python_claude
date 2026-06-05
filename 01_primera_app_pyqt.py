import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt6.QtCore import Qt

class FinestraPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Primera App PyQt")
        self.setGeometry(100, 100, 600, 400)  # x, y, width, height
        
        # Widget central
        label = QLabel("Hola, PyQt!", self)
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setStyleSheet("""
            font-size: 24px;
            font-weight: bold;
            color: #2c3e50;
        """)
        
        self.setCentralWidget(label)

# Punt d'entrada de l'aplicació
if __name__ == "__main__":
    app = QApplication(sys.argv)
    finestra = FinestraPrincipal()
    finestra.show()
    sys.exit(app.exec())
