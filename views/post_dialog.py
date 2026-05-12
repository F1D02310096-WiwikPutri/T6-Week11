"""
Nama: Wiwik Putri
NIM: F1D02310096
Kelas: C
"""

from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QFormLayout, QHBoxLayout,
    QLineEdit, QTextEdit, QComboBox, QPushButton, 
    QMessageBox, QLabel
)
from utils.constants import STATUS_OPTIONS, MAIN_STYLE
from models.post_model import Post

class PostDialog(QDialog):
    def __init__(self, parent=None, title: str = "", post: Post = None):
        super().__init__(parent)
        self.post = post
        self.setWindowTitle(title)
        self.setModal(True)
        self.setMinimumWidth(500)
        self.setStyleSheet(MAIN_STYLE)
        self.init_ui()
        
        if post:
            self.load_post_data()
    
    def init_ui(self):
        layout = QVBoxLayout(self)
        
        form_layout = QFormLayout()
        
        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Masukkan judul post")
        
        self.author_input = QLineEdit()
        self.author_input.setPlaceholderText("Masukkan nama penulis")
        
        self.slug_input = QLineEdit()
        self.slug_input.setPlaceholderText("contoh: judul-post-unik")
        
        self.status_combo = QComboBox()
        self.status_combo.addItems(STATUS_OPTIONS)
        
        self.body_input = QTextEdit()
        self.body_input.setMinimumHeight(150)
        self.body_input.setPlaceholderText("Masukkan konten post...")
        
        form_layout.addRow("Title*:", self.title_input)
        form_layout.addRow("Author*:", self.author_input)
        form_layout.addRow("Slug* (unique):", self.slug_input)
        form_layout.addRow("Status:", self.status_combo)
        form_layout.addRow("Body*:", self.body_input)
        
        layout.addLayout(form_layout)
        
        btn_layout = QHBoxLayout()
        self.btn_save = QPushButton("💾 Simpan")
        self.btn_cancel = QPushButton("❌ Batal")
        
        self.btn_save.clicked.connect(self.accept)
        self.btn_cancel.clicked.connect(self.reject)
        
        btn_layout.addWidget(self.btn_save)
        btn_layout.addWidget(self.btn_cancel)
        layout.addLayout(btn_layout)
    
    def load_post_data(self):
        if self.post:
            self.title_input.setText(self.post.title)
            self.author_input.setText(self.post.author)
            self.slug_input.setText(self.post.slug)
            self.status_combo.setCurrentText(self.post.status)
            self.body_input.setPlainText(self.post.body)
    
    def get_post(self):
        title = self.title_input.text().strip()
        author = self.author_input.text().strip()
        slug = self.slug_input.text().strip()
        status = self.status_combo.currentText()
        body = self.body_input.toPlainText().strip()
        
        if not all([title, author, slug, body]):
            QMessageBox.warning(self, "Validasi", "Semua field wajib diisi!")
            return None
        
        return Post(
            id=self.post.id if self.post else None,
            title=title,
            author=author,
            slug=slug,
            status=status,
            body=body
        )
    
    def accept(self):
        if self.get_post() is not None:
            super().accept()


class CommentDialog(QDialog):
    def __init__(self, parent=None, post_id: int = None):
        super().__init__(parent)
        self.post_id = post_id
        self.setWindowTitle("💬 Tambah Komentar")
        self.setModal(True)
        self.setMinimumWidth(400)
        self.setStyleSheet(MAIN_STYLE)
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout(self)
        
        form_layout = QFormLayout()
        
        self.author_input = QLineEdit()
        self.author_input.setPlaceholderText("Nama Anda")
        
        self.body_input = QTextEdit()
        self.body_input.setMinimumHeight(100)
        self.body_input.setPlaceholderText("Tulis komentar Anda...")
        
        form_layout.addRow("Author*:", self.author_input)
        form_layout.addRow("Comment*:", self.body_input)
        
        layout.addLayout(form_layout)
        
        btn_layout = QHBoxLayout()
        self.btn_save = QPushButton("💬 Kirim Komentar")
        self.btn_cancel = QPushButton("❌ Batal")
        
        self.btn_save.clicked.connect(self.accept)
        self.btn_cancel.clicked.connect(self.reject)
        
        btn_layout.addWidget(self.btn_save)
        btn_layout.addWidget(self.btn_cancel)
        layout.addLayout(btn_layout)
    
    def get_comment_data(self):
        author = self.author_input.text().strip()
        body = self.body_input.toPlainText().strip()
        
        if not all([author, body]):
            QMessageBox.warning(self, "Validasi", "Author dan komentar tidak boleh kosong!")
            return None
        
        return {
            'author': author,
            'body': body
        }
    
    def accept(self):
        if self.get_comment_data() is not None:
            super().accept()