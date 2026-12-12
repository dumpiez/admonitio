from PySide6.QtCore import Qt, Signal, Slot
from PySide6.QtWidgets import (
    QCheckBox,
    QFileDialog,
    QHBoxLayout,
    QPushButton,
    QWidget,
)


class Settings(QWidget):
    gif_changed_signal = Signal(str)
    audio_changed_signal = Signal(str)

    def __init__(self):
        super().__init__()

        self.gif_path = None
        self.audio_path = None

        self.tray_toggle = QCheckBox("Minimize to system tray")
        self.tray_toggle.setChecked(False)

        self.gif_picker = QPushButton("Change GIF")
        self.audio_picker = QPushButton("Change Audio")

        layout = QHBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignLeft)
        layout.addWidget(self.tray_toggle)
        layout.addWidget(self.gif_picker)
        layout.addWidget(self.audio_picker)

        self.gif_picker.clicked.connect(self.open_gif_picker)
        self.audio_picker.clicked.connect(self.open_audio_picker)

    @Slot()
    def open_gif_picker(self):
        gif_path, _ = QFileDialog.getOpenFileName(
            self, "Select a GIF file", "", "GIF (*.gif)"
        )

        if gif_path:
            self.gif_path = gif_path
            self.gif_changed_signal.emit(gif_path)

    @Slot()
    def open_audio_picker(self):
        audio_path, _ = QFileDialog.getOpenFileName(
            self, "Select an Audio File", "", "Audio (*.mp3 *.m4a *.aac *.ogg *.wav)"
        )

        if audio_path:
            self.audio_path = audio_path
            self.audio_changed_signal.emit(audio_path)
