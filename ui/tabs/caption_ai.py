import os
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QLineEdit, QTableWidget, QTableWidgetItem, QFileDialog,
    QProgressBar, QComboBox, QHeaderView, QMessageBox, QColorDialog
)
from PyQt6.QtCore import Qt

from core.caption_worker import CaptionWorker
from utils.paths import BASE_DIR


class CaptionAITab(QWidget):
    def __init__(self):
        super().__init__()
        self.video_paths = []
        self.output_folder = 'output'
        self.worker = None
        self.fonts_folder =  os.path.join(BASE_DIR, 'fonts')   # default folder fonts
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # === Top Buttons ===
        top_buttons = QHBoxLayout()
        
        btn_add_video = QPushButton("➕ Tambah Video")
        btn_add_video.clicked.connect(self.add_video)
        
        btn_add_folder = QPushButton("📁 Tambah Folder")
        btn_add_folder.clicked.connect(self.add_folder)
        
        btn_output = QPushButton("📂 Output Folder")
        btn_output.clicked.connect(self.select_output_folder)
        
        btn_batch = QPushButton("🚀 Mulai Batch Caption")
        btn_batch.clicked.connect(self.start_batch_processing)
        
        top_buttons.addWidget(btn_add_video)
        top_buttons.addWidget(btn_add_folder)
        top_buttons.addStretch()
        top_buttons.addWidget(btn_output)
        top_buttons.addWidget(btn_batch)
        layout.addLayout(top_buttons)
        
        # === Video Table ===
        video_section = QVBoxLayout()
        video_label = QLabel("Video")
        video_label.setStyleSheet("font-size: 14px; font-weight: bold; color: #8a8a9a;")
        video_section.addWidget(video_label)
        
        self.video_table = QTableWidget()
        self.video_table.setColumnCount(3)
        self.video_table.setHorizontalHeaderLabels(["Video", "Progress", "Aksi"])
        self.video_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        self.video_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Fixed)
        self.video_table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeMode.Fixed)
        self.video_table.setColumnWidth(1, 150)
        self.video_table.setColumnWidth(2, 100)
        self.video_table.setMinimumHeight(100)  # ⬅️ table height increased
        video_section.addWidget(self.video_table)
        layout.addLayout(video_section)
        
        # === Caption Style Section ===
        style_section = QVBoxLayout()
        style_label = QLabel("Caption Style")
        style_label.setStyleSheet("font-size: 14px; font-weight: bold; color: #8a8a9a;")
        style_section.addWidget(style_label)
        
        # Style Pack - Full Width
        style_row = QHBoxLayout()
        lbl_style = QLabel("Style Pack")
        lbl_style.setMinimumWidth(120)
        self.style_combo = QComboBox()
        self.style_combo.addItems(["CapCut Pop", "Classic", "Modern", "Minimal"])
        self.style_combo.setMinimumWidth(400)
        style_row.addWidget(lbl_style)
        style_row.addWidget(self.style_combo)
        style_row.addStretch()
        style_section.addLayout(style_row)
        
        # Mode - Full Width
        mode_row = QHBoxLayout()
        lbl_mode = QLabel("Mode")
        lbl_mode.setMinimumWidth(120)
        self.mode_combo = QComboBox()
        self.mode_combo.addItems(["Word Accent", "Full Sentence", "Line by Line"])
        self.mode_combo.setMinimumWidth(400)
        mode_row.addWidget(lbl_mode)
        mode_row.addWidget(self.mode_combo)
        mode_row.addStretch()
        style_section.addLayout(mode_row)
        
        # Accent Color - Full Width
        color_row = QHBoxLayout()
        lbl_color = QLabel("Accent Color")
        lbl_color.setMinimumWidth(120)
        self.color_input = QLineEdit("#ff583a")
        self.color_input.setMinimumWidth(400)
        btn_color_picker = QPushButton("🎨")
        btn_color_picker.setMaximumWidth(50)
        btn_color_picker.clicked.connect(self.pick_color)
        color_row.addWidget(lbl_color)
        color_row.addWidget(self.color_input)
        color_row.addWidget(btn_color_picker)
        color_row.addStretch()
        style_section.addLayout(color_row)
        
        # Override Font - Dropdown from fonts folder
        font_row = QHBoxLayout()
        lbl_font = QLabel('Font')
        lbl_font.setMinimumWidth(120)
        self.font_combo = QComboBox()
        self.load_fonts_into_dropdown()
        self.font_combo.setMinimumWidth(400)
        self.font_combo.setMaxVisibleItems(10)
        font_row.addWidget(lbl_font)
        font_row.addWidget(self.font_combo)
        font_row.addStretch()
        style_section.addLayout(font_row)
        
        layout.addLayout(style_section)
        
        # === Bottom Progress & Log ===
        bottom_section = QHBoxLayout()
        progress_layout = QVBoxLayout()
        progress_label = QLabel("Progress")
        progress_label.setStyleSheet("font-size: 12px; color: #8a8a9a;")
        self.progress_bar = QProgressBar()
        self.progress_bar.setMaximumHeight(25)
        self.progress_status = QLabel("Ready")
        self.progress_status.setStyleSheet("color: #8a8a9a; font-size: 11px;")
        progress_layout.addWidget(progress_label)
        progress_layout.addWidget(self.progress_bar)
        progress_layout.addWidget(self.progress_status)
        
        btn_export_log = QPushButton("📄 Export Log")
        btn_export_log.setMaximumWidth(150)
        btn_export_log.clicked.connect(self.export_log)
        
        bottom_section.addLayout(progress_layout)
        bottom_section.addWidget(btn_export_log, alignment=Qt.AlignmentFlag.AlignBottom)
        layout.addLayout(bottom_section)
    
    # === Utility ===
    def load_fonts_into_dropdown(self):
        self.font_combo.clear()
        self.font_combo.addItem("Default")  # first option
        if os.path.exists(self.fonts_folder):
            for file in os.listdir(self.fonts_folder):
                if file.lower().endswith(('.ttf', '.otf')):
                    self.font_combo.addItem(file)
    
    def add_video(self):
        files, _ = QFileDialog.getOpenFileNames(
            self, "Select Videos", "", "Video Files (*.mp4 *.avi *.mov *.mkv)"
        )
        if files:
            for file in files:
                if file not in self.video_paths:
                    self.video_paths.append(file)
            self.update_video_table()
    
    def add_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Select Folder")
        if folder:
            for file in os.listdir(folder):
                if file.lower().endswith(('.mp4', '.avi', '.mov', '.mkv')):
                    full_path = os.path.join(folder, file)
                    if full_path not in self.video_paths:
                        self.video_paths.append(full_path)
            self.update_video_table()
    
    def select_output_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Select Output Folder")
        if folder:
            self.output_folder = folder
            QMessageBox.information(self, "Output Folder", f"Output folder set to:\n{folder}")
    
    def pick_color(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.color_input.setText(color.name())
    
    def update_video_table(self):
        self.video_table.setRowCount(len(self.video_paths))
        for idx, path in enumerate(self.video_paths):
            filename = os.path.basename(path)
            self.video_table.setItem(idx, 0, QTableWidgetItem(filename))
            
            progress_bar = QProgressBar()
            progress_bar.setMaximumHeight(20)
            self.video_table.setCellWidget(idx, 1, progress_bar)
            
            btn_remove = QPushButton("Remove")
            btn_remove.clicked.connect(lambda checked, p=path: self.remove_video(p))
            self.video_table.setCellWidget(idx, 2, btn_remove)
    
    def remove_video(self, path):
        if path in self.video_paths:
            self.video_paths.remove(path)
            self.update_video_table()
    
    def start_batch_processing(self):
        if not self.video_paths:
            QMessageBox.warning(self, "No Videos", "Please add videos first!")
            return
        
        if self.worker and self.worker.isRunning():
            QMessageBox.warning(self, "Processing", "Already processing videos!")
            return
        
        selected_font = self.font_combo.currentText()
        font_path = None
        if selected_font != "Default":
            font_path = os.path.join(self.fonts_folder, selected_font)
        
        self.progress_bar.setValue(0)
        self.progress_status.setText("Starting...")
        
        self.worker = CaptionWorker(
            video_paths=self.video_paths,
            style_pack=self.style_combo.currentText(),
            mode=self.mode_combo.currentText(),
            accent_color=self.color_input.text(),
            override_font=font_path,
            output_folder=self.output_folder
        )
        
        self.worker.progress.connect(self.on_progress)
        self.worker.finished.connect(self.on_finished)
        self.worker.error.connect(self.on_error)
        self.worker.start()
    
    def on_progress(self, value, message):
        self.progress_bar.setValue(value)
        self.progress_status.setText(message)
    
    def on_finished(self):
        QMessageBox.information(self, "Complete", "All videos processed successfully!")
        self.progress_status.setText("Completed")
    
    def on_error(self, error_msg):
        QMessageBox.critical(self, "Error", f"An error occurred:\n{error_msg}")
        self.progress_status.setText(f"Error: {error_msg}")
    
    def export_log(self):
        QMessageBox.information(self, "Export Log", "Log export feature coming soon!")
