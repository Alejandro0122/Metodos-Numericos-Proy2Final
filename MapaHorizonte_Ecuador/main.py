import sys
from PyQt6.QtWidgets import QApplication
from GUI.selector_mapa import SelectorMapa  # asegúrate que la clase se llame exactamente así

if __name__ == "__main__":
    app = QApplication(sys.argv)
    selector = SelectorMapa()
    selector.show()
    sys.exit(app.exec())

# AIzaSyBpF_oRSFHSXWTGru4cgNHDMv1s8SaNS2w