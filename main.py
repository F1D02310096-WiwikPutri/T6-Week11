"""
Nama: Wiwik Putri
NIM: F1D02310096
Kelas: C
"""

import sys
from PySide6.QtWidgets import QApplication
from views.main_window import MainWindow
from controllers.post_controller import PostController

def main():
    app = QApplication(sys.argv)
    
    window = MainWindow()
    controller = PostController(window)
    controller.load_all_posts()
    
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()