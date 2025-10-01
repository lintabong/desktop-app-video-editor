"""
Main Window with tabbed interface
"""

from PyQt6.QtWidgets import (
    QMainWindow, QTabWidget, QVBoxLayout, 
    QWidget, QStatusBar, QMessageBox,
    QApplication
)
from PyQt6.QtCore import Qt
from .tabs.caption_ai import CaptionAITab
# from .tabs.auto_video_mixer import AutoVideoMixerTab
# from .tabs.auto_cutter_video import AutoCutterVideoTab
# from .tabs.multi_video_joiner import MultiVideoJoinerTab
# from .tabs.clipbot import ClipBotTab

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Video Designer v1.0')
        self.setGeometry(200, 100, 700, 600)
        self.setMinimumSize(700, 600)
        self.init_ui()

        self.center_on_screen()

    def closeEvent(self, event):
        reply = QMessageBox.question(
            self,
            "Exit",
            "Are you sure you want to exit?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            event.accept()
        else:
            event.ignore()

    def center_on_screen(self):
        """Center the window on the primary screen"""
        screen_geom = QApplication.primaryScreen().availableGeometry()
        win_geom = self.frameGeometry()
        x = (screen_geom.width() - win_geom.width()) // 2
        y = (screen_geom.height() - win_geom.height()) // 2
        self.move(x, y)
        
    def init_ui(self):
        """Initialize the user interface"""
        # Create central widget and layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Create tab widget
        self.tab_widget = QTabWidget()
        self.tab_widget.setDocumentMode(True)
        layout.addWidget(self.tab_widget)
        
        # Add tabs (uncomment as you create them)
        # self.auto_video_mixer_tab = AutoVideoMixerTab()
        # self.auto_cutter_tab = AutoCutterVideoTab()
        self.caption_ai_tab = CaptionAITab()
        # self.multi_joiner_tab = MultiVideoJoinerTab()
        # self.clipbot_tab = ClipBotTab()
        
        # self.tab_widget.addTab(self.auto_video_mixer_tab, "AIGC Auto Video Mixer")
        # self.tab_widget.addTab(self.auto_cutter_tab, "Auto Cutter Video")
        self.tab_widget.addTab(self.caption_ai_tab, "Caption AI")
        # self.tab_widget.addTab(self.multi_joiner_tab, "Multi Video Joiner")
        # self.tab_widget.addTab(self.clipbot_tab, "ClipBot")
        
        # Create status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Ready")
        
    def show_about(self):
        """Show about dialog"""
        QMessageBox.about(
            self, 
            "About Video Designer", 
            "Video Designer v1.0\n\nA comprehensive tool for video editing and automation"
        )