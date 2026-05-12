"""
Nama: Wiwik Putri
NIM: F1D02310096
Kelas: C
"""

from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Post:
    id: Optional[int] = None
    title: str = ""
    author: str = ""
    slug: str = ""
    status: str = "draft"
    body: str = ""
    comments: List[dict] = None
    
    def __post_init__(self):
        if self.comments is None:
            self.comments = []
    
    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id=data.get('id'),
            title=data.get('title', ''),
            author=data.get('author', ''),
            slug=data.get('slug', ''),
            status=data.get('status', 'draft'),
            body=data.get('body', ''),
            comments=data.get('comments', [])
        )
    
    def to_dict(self) -> dict:
        return {
            'title': self.title,
            'author': self.author,
            'slug': self.slug,
            'status': self.status,
            'body': self.body
        }