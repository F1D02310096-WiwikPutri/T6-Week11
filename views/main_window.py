"""
Nama: Wiwik Putri
NIM: F1D02310096
Kelas: C
"""

from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTableWidget, QTableWidgetItem, QPushButton,
    QLabel, QGroupBox, QFormLayout, QTextEdit,
    QSplitter, QProgressBar, QHeaderView
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from utils.constants import TABLE_HEADERS, MAIN_STYLE, COLORS

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(MAIN_STYLE)
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle("Post Manager - Wiwik Putri F1D02310096")
        self.setGeometry(100, 100, 1400, 800)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QHBoxLayout(central_widget)
        
        splitter = QSplitter(Qt.Horizontal)
        main_layout.addWidget(splitter)
        
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        
        header_label = QLabel("Daftar Posts")
        header_label.setFont(QFont("Arial", 14, QFont.Bold))
        header_label.setStyleSheet(f"color: {COLORS['pink_light']}; padding: 10px;")
        left_layout.addWidget(header_label)
        
        self.loading_bar = QProgressBar()
        self.loading_bar.setVisible(False)
        left_layout.addWidget(self.loading_bar)
        
        self.table = QTableWidget()
        self.table.setColumnCount(len(TABLE_HEADERS))
        self.table.setHorizontalHeaderLabels(TABLE_HEADERS)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        left_layout.addWidget(self.table)
        
        btn_layout = QHBoxLayout()
        
        self.btn_refresh = QPushButton("🔄 Refresh")
        self.btn_add = QPushButton("➕ Tambah")
        self.btn_edit = QPushButton("✏️ Edit")
        self.btn_delete = QPushButton("🗑️ Hapus")
        
        self.btn_edit.setEnabled(False)
        self.btn_delete.setEnabled(False)
        
        btn_layout.addWidget(self.btn_refresh)
        btn_layout.addWidget(self.btn_add)
        btn_layout.addWidget(self.btn_edit)
        btn_layout.addWidget(self.btn_delete)
        left_layout.addLayout(btn_layout)
        
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        
        detail_group = QGroupBox("📄 Detail Post")
        detail_layout = QFormLayout(detail_group)
        
        self.detail_title = QLabel("-")
        self.detail_title.setWordWrap(True)
        self.detail_author = QLabel("-")
        self.detail_slug = QLabel("-")
        self.detail_status = QLabel("-")
        
        self.detail_body = QTextEdit()
        self.detail_body.setReadOnly(True)
        self.detail_body.setMaximumHeight(150)
        
        self.detail_comments = QTextEdit()
        self.detail_comments.setReadOnly(True)
        self.detail_comments.setMaximumHeight(200)
        
        detail_layout.addRow("Title:", self.detail_title)
        detail_layout.addRow("Author:", self.detail_author)
        detail_layout.addRow("Slug:", self.detail_slug)
        detail_layout.addRow("Status:", self.detail_status)
        detail_layout.addRow("Body:", self.detail_body)
        detail_layout.addRow("Comments:", self.detail_comments)
        
        right_layout.addWidget(detail_group)
        
        self.btn_add_comment = QPushButton("💬 Tambah Komentar")
        self.btn_add_comment.setEnabled(False)
        self.btn_add_comment.setStyleSheet(f"""
            QPushButton {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 {COLORS['blue_accent']}, stop:1 {COLORS['blue_light']});
            }}
            QPushButton:hover {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 {COLORS['blue_light']}, stop:1 {COLORS['blue_accent']});
            }}
        """)
        right_layout.addWidget(self.btn_add_comment)
        
        splitter.addWidget(left_widget)
        splitter.addWidget(right_widget)
        splitter.setSizes([800, 500])
    
    def show_loading(self, show: bool):
        self.loading_bar.setVisible(show)
        if show:
            self.loading_bar.setRange(0, 0)
        else:
            self.loading_bar.setRange(0, 100)
    
    def update_table(self, posts):
        self.table.setRowCount(len(posts))
        for row, post in enumerate(posts):
            self.table.setItem(row, 0, QTableWidgetItem(str(post.get('id', ''))))
            self.table.setItem(row, 1, QTableWidgetItem(post.get('title', '')))
            self.table.setItem(row, 2, QTableWidgetItem(post.get('author', '')))
            self.table.setItem(row, 3, QTableWidgetItem(post.get('status', '')))
    
    def update_detail(self, post):
        self.detail_title.setText(post.get('title', '-'))
        self.detail_author.setText(post.get('author', '-'))
        self.detail_slug.setText(post.get('slug', '-'))
        
        status = post.get('status', '-')
        self.detail_status.setText(status)
        if status == 'published':
            self.detail_status.setStyleSheet("color: #00c853; font-weight: bold;")
        else:
            self.detail_status.setStyleSheet("color: #ff9800; font-weight: bold;")
        
        self.detail_body.setPlainText(post.get('body', '-'))
        
        comments = post.get('comments', [])
        if comments:
            comments_text = ""
            for comment in comments:
                comments_text += f"👤 {comment.get('author', 'Unknown')}:\n"
                comments_text += f"   {comment.get('body', '')}\n"
                comments_text += f"   📅 {comment.get('created_at', '')}\n"
                comments_text += "-" * 40 + "\n"
            self.detail_comments.setPlainText(comments_text)
        else:
            self.detail_comments.setPlainText("Belum ada komentar")
    
    def clear_detail(self):
        self.detail_title.setText("-")
        self.detail_author.setText("-")
        self.detail_slug.setText("-")
        self.detail_status.setText("-")
        self.detail_body.clear()
        self.detail_comments.clear()
        self.btn_add_comment.setEnabled(False)
    
    def get_selected_post_id(self):
        selected_items = self.table.selectedItems()
        if selected_items:
            return int(self.table.item(selected_items[0].row(), 0).text())
        return None
    
    def enable_action_buttons(self, enabled: bool):
        self.btn_edit.setEnabled(enabled)
        self.btn_delete.setEnabled(enabled)
        self.btn_add_comment.setEnabled(enabled)