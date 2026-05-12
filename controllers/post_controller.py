"""
Nama: Wiwik Putri
NIM: F1D02310096
Kelas: C
"""

from PySide6.QtWidgets import QMessageBox
from workers.api_worker import APIWorker
from views.post_dialog import PostDialog, CommentDialog
from models.post_model import Post

class PostController:
    def __init__(self, main_window):
        self.main_window = main_window
        self.current_post_id = None
        self.current_post_data = None
        self.current_worker = None
        
        self.main_window.btn_refresh.clicked.connect(self.load_all_posts)
        self.main_window.btn_add.clicked.connect(self.show_add_dialog)
        self.main_window.btn_edit.clicked.connect(self.show_edit_dialog)
        self.main_window.btn_delete.clicked.connect(self.delete_post)
        self.main_window.btn_add_comment.clicked.connect(self.show_comment_dialog)
        self.main_window.table.itemSelectionChanged.connect(self.on_post_selected)
    
    def load_all_posts(self):
        self.main_window.show_loading(True)
        self.main_window.btn_refresh.setEnabled(False)
        
        self.current_worker = APIWorker('GET_ALL')
        self.current_worker.finished.connect(self.on_posts_loaded)
        self.current_worker.error.connect(self.on_api_error)
        self.current_worker.start()
    
    def on_posts_loaded(self, response):
        self.main_window.show_loading(False)
        self.main_window.btn_refresh.setEnabled(True)
        
        if isinstance(response, dict) and 'data' in response:
            posts = response['data']
        elif isinstance(response, list):
            posts = response
        else:
            posts = []
        
        self.main_window.update_table(posts)
        QMessageBox.information(self.main_window, "Success", f"Berhasil memuat {len(posts)} posts")
    
    def on_post_selected(self):
        post_id = self.main_window.get_selected_post_id()
        if post_id:
            self.current_post_id = post_id
            self.main_window.enable_action_buttons(True)
            self.load_post_detail(post_id)
        else:
            self.current_post_id = None
            self.main_window.enable_action_buttons(False)
            self.main_window.clear_detail()
    
    def load_post_detail(self, post_id: int):
        self.main_window.show_loading(True)
        
        self.current_worker = APIWorker('GET_ONE', post_id=post_id)
        self.current_worker.finished.connect(self.on_detail_loaded)
        self.current_worker.error.connect(self.on_api_error)
        self.current_worker.start()
    
    def on_detail_loaded(self, response):
        self.main_window.show_loading(False)
        
        if isinstance(response, dict) and 'data' in response:
            self.current_post_data = response['data']
        elif isinstance(response, dict):
            self.current_post_data = response
        else:
            self.current_post_data = {}
        
        self.main_window.update_detail(self.current_post_data)
    
    def show_add_dialog(self):
        dialog = PostDialog(self.main_window, "Tambah Post Baru")
        if dialog.exec():
            post = dialog.get_post()
            if post:
                self.create_post(post)
    
    def show_edit_dialog(self):
        if not self.current_post_id:
            QMessageBox.warning(self.main_window, "Warning", "Silakan pilih post terlebih dahulu")
            return
        
        post = Post(
            id=self.current_post_id,
            title=self.main_window.detail_title.text(),
            author=self.main_window.detail_author.text(),
            slug=self.main_window.detail_slug.text(),
            status=self.main_window.detail_status.text(),
            body=self.main_window.detail_body.toPlainText()
        )
        
        dialog = PostDialog(self.main_window, "Edit Post", post)
        if dialog.exec():
            updated_post = dialog.get_post()
            if updated_post:
                self.update_post(updated_post)
    
    def show_comment_dialog(self):
        if not self.current_post_id:
            QMessageBox.warning(self.main_window, "Warning", "Silakan pilih post terlebih dahulu")
            return
        
        dialog = CommentDialog(self.main_window, self.current_post_id)
        if dialog.exec():
            comment_data = dialog.get_comment_data()
            if comment_data:
                self.add_comment(comment_data)
    
    def add_comment(self, comment_data: dict):
        self.main_window.show_loading(True)
        
        self.current_worker = APIWorker('POST_COMMENT', data=comment_data, post_id=self.current_post_id)
        self.current_worker.finished.connect(self.on_comment_added)
        self.current_worker.error.connect(self.on_api_error)
        self.current_worker.start()
    
    def on_comment_added(self, response):
        self.main_window.show_loading(False)
        QMessageBox.information(self.main_window, "Success", "Komentar berhasil ditambahkan!")
        self.load_post_detail(self.current_post_id)
    
    def create_post(self, post: Post):
        self.main_window.show_loading(True)
        
        self.current_worker = APIWorker('POST', data=post.to_dict())
        self.current_worker.finished.connect(self.on_post_created)
        self.current_worker.error.connect(self.on_api_error)
        self.current_worker.start()
    
    def on_post_created(self, response):
        self.main_window.show_loading(False)
        post_id = response.get('id') or response.get('data', {}).get('id')
        QMessageBox.information(self.main_window, "Success", f"Post berhasil dibuat dengan ID: {post_id}")
        self.load_all_posts()
    
    def update_post(self, post: Post):
        self.main_window.show_loading(True)
        
        self.current_worker = APIWorker('PUT', data=post.to_dict(), post_id=post.id)
        self.current_worker.finished.connect(self.on_post_updated)
        self.current_worker.error.connect(self.on_api_error)
        self.current_worker.start()
    
    def on_post_updated(self, response):
        self.main_window.show_loading(False)
        QMessageBox.information(self.main_window, "Success", "Post berhasil diupdate")
        self.load_all_posts()
    
    def delete_post(self):
        if not self.current_post_id:
            QMessageBox.warning(self.main_window, "Warning", "Silakan pilih post terlebih dahulu")
            return
        
        reply = QMessageBox.question(
            self.main_window, "Konfirmasi Hapus",
            f"Apakah Anda yakin ingin menghapus post ID {self.current_post_id}?\nSEMUA KOMENTAR akan ikut terhapus!",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.main_window.show_loading(True)
            self.current_worker = APIWorker('DELETE', post_id=self.current_post_id)
            self.current_worker.finished.connect(self.on_post_deleted)
            self.current_worker.error.connect(self.on_api_error)
            self.current_worker.start()
    
    def on_post_deleted(self, response):
        self.main_window.show_loading(False)
        QMessageBox.information(self.main_window, "Success", "Post berhasil dihapus")
        self.current_post_id = None
        self.main_window.clear_detail()
        self.load_all_posts()
    
    def on_api_error(self, error_msg: str):
        self.main_window.show_loading(False)
        self.main_window.btn_refresh.setEnabled(True)
        
        if "422" in error_msg or "slug" in error_msg.lower():
            QMessageBox.warning(self.main_window, "Validation Error", "Slug harus unik! Silakan gunakan slug yang berbeda.")
        else:
            QMessageBox.critical(self.main_window, "API Error", f"Terjadi kesalahan:\n{error_msg}")