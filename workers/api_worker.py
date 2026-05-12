"""
Nama: Wiwik Putri
NIM: F1D02310096
Kelas: C
"""

import requests
import json
import os
from datetime import datetime
from PySide6.QtCore import QThread, Signal
from utils.constants import BASE_URL, TIMEOUT

class APIWorker(QThread):
    finished = Signal(object)
    error = Signal(str)
    
    def __init__(self, method: str, data: dict = None, post_id: int = None, comment_id: int = None):
        super().__init__()
        self.method = method
        self.data = data
        self.post_id = post_id
        self.comment_id = comment_id
        self.comments_file = "data/comments.json"
    
    def _load_comments(self):
        if not os.path.exists(self.comments_file):
            os.makedirs("data", exist_ok=True)
            with open(self.comments_file, 'w') as f:
                json.dump({"comments": []}, f)
        
        with open(self.comments_file, 'r') as f:
            return json.load(f)
    
    def _save_comments(self, comments_data):
        with open(self.comments_file, 'w') as f:
            json.dump(comments_data, f, indent=2)
    
    def run(self):
        try:
            if self.method == 'GET_ALL':
                response = requests.get(BASE_URL, timeout=TIMEOUT)
                if response.status_code in [200, 201]:
                    self.finished.emit(response.json())
                else:
                    self.error.emit(f"HTTP Error {response.status_code}")
                    
            elif self.method == 'GET_ONE':
                response = requests.get(f"{BASE_URL}/{self.post_id}", timeout=TIMEOUT)
                if response.status_code in [200, 201]:
                    post_data = response.json()
                    # Tambahkan komentar lokal ke post
                    comments_data = self._load_comments()
                    post_comments = [c for c in comments_data['comments'] if c['post_id'] == self.post_id]
                    if 'data' in post_data:
                        post_data['data']['comments'] = post_comments
                    else:
                        post_data['comments'] = post_comments
                    self.finished.emit(post_data)
                else:
                    self.error.emit(f"HTTP Error {response.status_code}")
                    
            elif self.method == 'POST':
                response = requests.post(BASE_URL, json=self.data, headers={'Content-Type': 'application/json'}, timeout=TIMEOUT)
                if response.status_code in [200, 201]:
                    self.finished.emit(response.json())
                else:
                    self.error.emit(f"HTTP Error {response.status_code}")
                    
            elif self.method == 'PUT':
                response = requests.put(f"{BASE_URL}/{self.post_id}", json=self.data, headers={'Content-Type': 'application/json'}, timeout=TIMEOUT)
                if response.status_code in [200, 201]:
                    self.finished.emit(response.json())
                else:
                    self.error.emit(f"HTTP Error {response.status_code}")
                    
            elif self.method == 'DELETE':
                response = requests.delete(f"{BASE_URL}/{self.post_id}", timeout=TIMEOUT)
                if response.status_code in [200, 201]:
                    # Hapus juga komentar dari file lokal
                    comments_data = self._load_comments()
                    comments_data['comments'] = [c for c in comments_data['comments'] if c['post_id'] != self.post_id]
                    self._save_comments(comments_data)
                    self.finished.emit({"success": True})
                else:
                    self.error.emit(f"HTTP Error {response.status_code}")
                    
            elif self.method == 'POST_COMMENT':
                # Simpan komentar ke file JSON lokal
                comments_data = self._load_comments()
                
                new_comment = {
                    'id': len(comments_data['comments']) + 1,
                    'post_id': self.post_id,
                    'author': self.data.get('author'),
                    'body': self.data.get('body'),
                    'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                
                comments_data['comments'].append(new_comment)
                self._save_comments(comments_data)
                self.finished.emit(new_comment)
                
        except requests.exceptions.Timeout:
            self.error.emit(f"Timeout: Server tidak merespon setelah {TIMEOUT} detik")
        except requests.exceptions.ConnectionError:
            self.error.emit("Connection Error: Gagal terhubung ke server")
        except Exception as e:
            self.error.emit(f"Error: {str(e)}")