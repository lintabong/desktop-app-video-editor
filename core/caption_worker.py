
import os
from PyQt6.QtCore import QThread, pyqtSignal

from workers.caption_ai import add_subtitles_to_videos


class CaptionWorker(QThread):
    progress = pyqtSignal(int, str)
    finished = pyqtSignal()
    error = pyqtSignal(str)
    
    def __init__(self, video_paths, style_pack, mode, accent_color, override_font, output_folder):
        super().__init__()
        self.video_paths = video_paths
        self.style_pack = style_pack
        self.mode = mode
        self.accent_color = accent_color
        self.override_font = override_font
        self.output_folder = output_folder
        self._is_running = True
    
    def run(self):
        try:
            total = len(self.video_paths)
            for idx, video_path in enumerate(self.video_paths):
                if not self._is_running:
                    break

                filename = os.path.basename(video_path)
                self.progress.emit(int((idx / total) * 100), f"Processing: {filename}")
                
                add_subtitles_to_videos(
                    video_paths=[video_path],
                    model_path="tools/faster-whisper-small",
                    font_path=self.override_font if self.override_font else "fonts/OpenSans-Regular.ttf",
                    font_size=48,
                    font_color=self.accent_color,
                    stroke_color="black",
                    stroke_width=2,
                    export_folder=self.output_folder
                )
            
            self.progress.emit(100, "Completed!")
            self.finished.emit()
        except Exception as e:
            self.error.emit(str(e))
    
    def stop(self):
        self._is_running = False