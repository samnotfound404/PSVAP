from PySide6.QtWidgets import QWidget, QHBoxLayout, QPushButton, QSlider, QLabel
from PySide6.QtCore import Qt, QTimer

class PlaybackController(QWidget):
    """UI component for trajectory navigation."""
    
    def __init__(self, n_frames, on_frame_change_callback):
        super().__init__()
        self.n_frames = n_frames
        self.callback = on_frame_change_callback
        self.fps = 10
        
        self.timer = QTimer()
        self.timer.timeout.connect(self.increment_frame)
        
        self._init_ui()

    def _init_ui(self):
        layout = QHBoxLayout(self)
        
        self.btn_play = QPushButton("▶")
        self.btn_play.clicked.connect(self.toggle_play)
        
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(0, self.n_frames - 1)
        self.slider.valueChanged.connect(self.callback)
        
        self.label = QLabel(f"0 / {self.n_frames - 1}")
        
        layout.addWidget(self.btn_play)
        layout.addWidget(self.slider)
        layout.addWidget(self.label)

    def toggle_play(self):
        if self.timer.isActive():
            self.timer.stop()
            self.btn_play.setText("▶")
        else:
            self.timer.start(1000 // self.fps)
            self.btn_play.setText("⏸")

    def increment_frame(self):
        next_val = (self.slider.value() + 1) % self.n_frames
        self.slider.setValue(next_val)
        self.label.setText(f"{next_val} / {self.n_frames - 1}")