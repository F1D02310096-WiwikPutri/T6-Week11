"""
Nama: Wiwik Putri
NIM: F1D02310096
Kelas: C
"""

BASE_URL = "https://api.pahrul.my.id/api/posts"
TIMEOUT = 30
STATUS_OPTIONS = ['draft', 'published']
TABLE_HEADERS = ["ID", "Title", "Author", "Status"]

COLORS = {
    'primary_bg': '#1a1a2e',
    'secondary_bg': '#16213e',
    'card_bg': '#0f3460',
    'pink_accent': '#e94560',
    'pink_light': '#ff6b8b',
    'blue_accent': '#00b4d8',
    'blue_light': '#48cae4',
    'text_light': '#eeeeee',
}

MAIN_STYLE = f"""
QMainWindow {{
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 {COLORS['primary_bg']}, stop:1 {COLORS['secondary_bg']});
}}
QLabel {{
    color: {COLORS['text_light']};
}}
QGroupBox {{
    font-weight: bold;
    border: 2px solid {COLORS['pink_accent']};
    border-radius: 10px;
    margin-top: 10px;
    padding-top: 10px;
    color: {COLORS['text_light']};
}}
QGroupBox::title {{
    color: {COLORS['pink_accent']};
}}
QTableWidget {{
    background-color: {COLORS['card_bg']};
    alternate-background-color: {COLORS['secondary_bg']};
    color: {COLORS['text_light']};
    gridline-color: {COLORS['pink_accent']};
    border-radius: 8px;
    selection-background-color: {COLORS['pink_accent']};
}}
QHeaderView::section {{
    background-color: {COLORS['pink_accent']};
    color: white;
    padding: 8px;
    font-weight: bold;
}}
QPushButton {{
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 {COLORS['pink_accent']}, stop:1 {COLORS['pink_light']});
    color: white;
    border: none;
    border-radius: 8px;
    padding: 8px 16px;
    font-weight: bold;
}}
QPushButton:hover {{
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 {COLORS['pink_light']}, stop:1 {COLORS['pink_accent']});
}}
QPushButton:disabled {{
    background: #555555;
    color: #888888;
}}
QTextEdit, QLineEdit, QComboBox {{
    background-color: {COLORS['card_bg']};
    color: {COLORS['text_light']};
    border: 1px solid {COLORS['blue_accent']};
    border-radius: 5px;
    padding: 5px;
}}
QProgressBar {{
    border: 2px solid {COLORS['blue_accent']};
    border-radius: 5px;
    color: white;
}}
QProgressBar::chunk {{
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 {COLORS['pink_accent']}, stop:1 {COLORS['blue_accent']});
    border-radius: 3px;
}}
QSplitter::handle {{
    background: {COLORS['pink_accent']};
    width: 2px;
}}
QDialog {{
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 {COLORS['primary_bg']}, stop:1 {COLORS['secondary_bg']});
}}
"""