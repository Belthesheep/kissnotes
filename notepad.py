import sys
from datetime import datetime
from PyQt5.QtWidgets import (QApplication, QTextEdit, QWidget, 
                              QVBoxLayout, QHBoxLayout, QMessageBox)
from PyQt5.QtGui import QColor, QFont, QTextCursor
from PyQt5.QtCore import Qt, QPoint

class TransparentNotepad(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("kissnotes")
        self.setGeometry(100, 100, 500, 400)
        
        # Enable frameless and transparent background
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground, True)
        
        # For window dragging
        self.drag_pos = None
        
        # Create main layout
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Create drag handle (60x20 box in top left)
        self.drag_handle = QWidget()
        self.drag_handle.setFixedSize(60, 20)
        self.drag_handle.setStyleSheet("background-color: #00ff00;")
        
        # Add drag handle to the layout
        top_layout = QHBoxLayout()
        top_layout.setContentsMargins(0, 0, 0, 0)
        top_layout.setSpacing(0)
        top_layout.addWidget(self.drag_handle)
        top_layout.addStretch()
        
        top_widget = QWidget()
        top_widget.setLayout(top_layout)
        top_widget.setStyleSheet("background-color: transparent;")
        top_widget.setFixedHeight(20)
        main_layout.addWidget(top_widget)
        
        # Create text area with translucent background and opaque text
        self.text_area = QTextEdit()
        self.text_area.setStyleSheet("""
            QTextEdit {
                background-color: rgba(10, 10, 10, 90);
                color: #00ff00;
                border: none;
                padding: 10px;
                font-family: Consolas;
                font-size: 16pt;
                font-weight: bold;
            }
        """)
        main_layout.addWidget(self.text_area)
    
    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Q and event.modifiers() == Qt.ControlModifier:
            self.close()
        elif event.key() == Qt.Key_S and event.modifiers() == Qt.ControlModifier:
            self.save_file()
        elif event.key() == Qt.Key_C and event.modifiers() == Qt.ControlModifier:
            self.copy_text()
        elif event.key() == Qt.Key_V and event.modifiers() == Qt.ControlModifier:
            self.paste_text()
        else:
            super().keyPressEvent(event)
    
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton and event.pos().x() < 60 and event.pos().y() < 20:
            self.drag_pos = event.globalPos() - self.geometry().topLeft()
        else:
            super().mousePressEvent(event)
    
    def mouseMoveEvent(self, event):
        if self.drag_pos is not None:
            self.move(event.globalPos() - self.drag_pos)
        else:
            super().mouseMoveEvent(event)
    
    def mouseReleaseEvent(self, event):
        self.drag_pos = None
        super().mouseReleaseEvent(event)
    
    def save_file(self):
        content = self.text_area.toPlainText()
        if not content.strip():
            QMessageBox.warning(self, "Empty", "Nothing to save!")
            return
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"note_{timestamp}.txt"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)
            QMessageBox.information(self, "Saved", f"Saved as {filename}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Could not save file: {e}")
    
    def copy_text(self):
        cursor = self.text_area.textCursor()
        if cursor.hasSelection():
            self.text_area.copy()
        else:
            # Copy all if no selection
            self.text_area.selectAll()
            self.text_area.copy()
    
    def paste_text(self):
        self.text_area.paste()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TransparentNotepad()
    window.show()
    sys.exit(app.exec_())