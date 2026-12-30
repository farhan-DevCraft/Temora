"""The countdown timer page — supports multiple independent timers."""

from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QFileDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea,
    QSizePolicy,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from app.audio import BUILTIN_SOUNDS, CUSTOM_SOUND_ID, AudioPlayer, SYSTEM_SOUND_ID
from app.config import Settings
from app.models import format_duration
from app.service.timer_service import TimerService
from app.theme import ThemeManager
from app.ui.widgets import Card, Chip, Divider, RingProgress, SectionHeader

PRESETS = (1, 3, 5, 10, 15, 25, 45, 60)


class TimerPanel(QFrame):
    """One independent countdown with presets, ring and controls."""

    def __init__(
        self,
        service: TimerService,
        settings: Settings,
        theme: ThemeManager,
        label: str = "Timer",
        on_remove=None,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.setObjectName("card")
        self._service = service
        self._settings = settings
        self._theme = theme
        self._on_remove = on_remove
        self._preset_chips: list[Chip] = []
        self._audio_player = AudioPlayer(self)
        self._audio_player.playback_error.connect(self._on_audio_error)
        self._beep_timer = QTimer(self)
        self._beep_timer.setInterval(2_500)
        self._beep_timer.timeout.connect(self._beep)
        self._sound_duration_timer = QTimer(self)
        self._sound_duration_timer.setSingleShot(True)
        self._sound_duration_timer.timeout.connect(self.stop_sound)

        body = QVBoxLayout(self)
        body.setContentsMargins(18, 16, 18, 16)
        body.setSpacing(12)

        header = QHBoxLayout()
        self._title = QLabel(label)
        self._title.setObjectName("h3")
        header.addWidget(self._title)
        header.addStretch(1)
        self._remove_btn = QPushButton("Remove")
        self._remove_btn.setObjectName("ghost")
        self._remove_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self._remove_btn.clicked.connect(self._request_remove)
        self._remove_btn.setVisible(False)
        header.addWidget(self._remove_btn)
        body.addLayout(header)

        # presets
        preset_row = QHBoxLayout()
        preset_row.setSpacing(6)
        preset_label = QLabel("Presets")
        preset_label.setObjectName("muted")
        preset_row.addWidget(preset_label)
        for minutes in PRESETS:
            chip = Chip(f"{minutes}m")
            chip.clicked.connect(lambda _c=False, value=minutes: self._apply_preset(value))
            self._preset_chips.append(chip)
            preset_row.addWidget(chip)
        preset_row.addStretch(1)
        body.addLayout(preset_row)

        # custom duration
        custom_row = QHBoxLayout()
        custom_row.setSpacing(6)
        custom_label = QLabel("Custom")
        custom_label.setObjectName("muted")
        custom_row.addWidget(custom_label)
        self._hours = self._make_spin(0, 23)
        self._minutes = self._make_spin(0, 59)
        self._seconds = self._make_spin(0, 59)
        custom_row.addWidget(self._hours)
        custom_row.addWidget(QLabel("h"))
        custom_row.addWidget(self._minutes)
        custom_row.addWidget(QLabel("m"))
        custom_row.addWidget(self._seconds)
        custom_row.addWidget(QLabel("s"))
        apply_button = QPushButton("Set")
        apply_button.clicked.connect(self._apply_custom)
        custom_row.addWidget(apply_button)
        custom_row.addStretch(1)
        body.addLayout(custom_row)

        body.addWidget(Divider())

        self._ring = RingProgress(theme)
        self._ring.setMinimumSize(160, 160)
        self._ring.setMaximumSize(200, 200)
        body.addWidget(self._ring, 0, Qt.AlignmentFlag.AlignHCenter)

        controls = QHBoxLayout()
        controls.setSpacing(8)
        controls.addStretch(1)
        self._primary_button = QPushButton("Start")
        self._primary_button.setObjectName("primary")
        self._primary_button.setMinimumWidth(100)
        self._primary_button.clicked.connect(self._on_primary)
        self._reset_button = QPushButton("Reset")
        self._reset_button.clicked.connect(self._service.reset)
        self._add_minute = QPushButton("+1 min")
        self._add_minute.clicked.connect(lambda: self._service.add_seconds(60))
        self._add_five = QPushButton("+5 min")
        self._add_five.clicked.connect(lambda: self._service.add_seconds(300))
        self._stop_sound_button = QPushButton("Stop sound")
        self._stop_sound_button.setObjectName("danger")
        self._stop_sound_button.clicked.connect(self.stop_sound)
        self._stop_sound_button.hide()
        controls.addWidget(self._reset_button)
        controls.addWidget(self._add_minute)
        controls.addWidget(self._add_five)
        controls.addWidget(self._stop_sound_button)
        controls.addWidget(self._primary_button)
        controls.addStretch(1)
        body.addLayout(controls)

        self._status = QLabel("Ready")
        self._status.setObjectName("muted")
        self._status.setAlignment(Qt.AlignmentFlag.AlignCenter)
        body.addWidget(self._status)

        service.tick.connect(self._on_tick)
        service.state_changed.connect(self._on_state_changed)
        service.finished.connect(self._on_finished)

        self._on_tick(service.remaining_ms, service.duration_ms)
        self._on_state_changed(service.state)

    def set_remove_visible(self, visible: bool) -> None:
        self._remove_btn.setVisible(bool(visible))

    def _request_remove(self) -> None:
        self.stop_sound()
        if self._service.is_active:
            self._service.reset()
        if self._on_remove:
            self._on_remove(self)

    @staticmethod
    def _make_spin(minimum: int, maximum: int) -> QSpinBox:
        spin = QSpinBox()
        spin.setRange(minimum, maximum)
        spin.setFixedWidth(56)
        spin.setAlignment(Qt.AlignmentFlag.AlignCenter)
        return spin

    def _apply_preset(self, minutes: int) -> None:
        self._service.set_duration(minutes * 60)
        self._hours.setValue(minutes // 60)
        self._minutes.setValue(minutes % 60)
        self._seconds.setValue(0)
        self._status.setText(f"{minutes} minute countdown ready")
        for chip in self._preset_chips:
            chip.setChecked(chip.text() == f"{minutes}m")

    def _apply_custom(self) -> None:
        total = self._hours.value() * 3600 + self._minutes.value() * 60 + self._seconds.value()
        if total <= 0:
            self._status.setText("Enter a duration above zero")
            return
        self._service.set_duration(total)
        for chip in self._preset_chips:
            chip.setChecked(False)
        self._status.setText(f"{format_duration(total * 1000)} countdown ready")

    def toggle(self) -> None:
        self._on_primary()

    def _on_primary(self) -> None:
        if self._service.state == TimerService.FINISHED:
            self._service.reset()
            self._service.start()
            return
        self._service.toggle()

    def _on_tick(self, remaining_ms: int, duration_ms: int) -> None:
        ratio = 0.0 if duration_ms <= 0 else 1.0 - (remaining_ms / duration_ms)
        rounded = ((remaining_ms + 999) // 1000) * 1000
        self._ring.set_value(ratio, format_duration(rounded), f"of {format_duration(duration_ms)}")

    def _on_state_changed(self, state: str) -> None:
        if state != TimerService.FINISHED:
            self.stop_sound()
        labels = {
            TimerService.IDLE: ("Start", "Ready"),
            TimerService.RUNNING: ("Pause", "Counting down"),
            TimerService.PAUSED: ("Resume", "Paused"),
            TimerService.FINISHED: ("Start again", "Finished"),
        }
        text, status = labels.get(state, ("Start", "Ready"))
        self._primary_button.setText(text)
        self._status.setText(status)
        editable = state in {TimerService.IDLE, TimerService.PAUSED, TimerService.FINISHED}
        self._hours.setEnabled(editable)
        self._minutes.setEnabled(editable)
        self._seconds.setEnabled(editable)
        for chip in self._preset_chips:
            chip.setEnabled(editable)

    def _on_finished(self) -> None:
        self._status.setText("Time is up")
        if not bool(self._settings.get("alarm_sound", True)):
            return
        duration = max(1, min(3_600, int(self._settings.get("timer_sound_duration_seconds", 30))))
        self._sound_duration_timer.start(duration * 1_000)
        sound_path = str(self._settings.get("timer_sound_path") or "")
        sound_id = str(self._settings.get("timer_sound_id") or "")
        if self._audio_player.play_choice(sound_id, sound_path):
            self._stop_sound_button.show()
        else:
            self._start_beeps()

    def _beep(self) -> None:
        if bool(self._settings.get("alarm_sound", True)):
            QApplication.beep()

    def _start_beeps(self) -> None:
        if not self._beep_timer.isActive():
            self._beep()
            self._beep_timer.start()

    def _on_audio_error(self, message: str) -> None:
        fallback = " Using system sound." if bool(self._settings.get("alarm_sound", True)) else ""
        self._status.setText(f"Could not play selected music: {message}.{fallback}")
        self._start_beeps()

    def stop_sound(self) -> None:
        self._sound_duration_timer.stop()
        self._beep_timer.stop()
        self._audio_player.stop()
        self._stop_sound_button.hide()


class TimerView(QWidget):
    """Multiple independent countdown timers plus shared sound preferences."""

    def __init__(
        self,
        service: TimerService,
        settings: Settings,
        theme: ThemeManager,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self._settings = settings
        self._theme = theme
        self._panels: list[TimerPanel] = []
        self._next_index = 1

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(12)
        root.addWidget(SectionHeader("Timer", "Create several countdowns and run them side by side."))

        # Shared sound preferences (apply to all timers).
        sound_card = Card(padding=16, spacing=10)
        sound_row = QHBoxLayout()
        sound_label = QLabel("Timer music")
        sound_label.setObjectName("muted")
        sound_row.addWidget(sound_label)
        self._sound_choice = QComboBox()
        self._refresh_sound_choice()
        self._sound_choice.currentIndexChanged.connect(self._on_sound_choice_changed)
        sound_row.addWidget(self._sound_choice, 1)
        choose_sound = QPushButton("Choose file")
        choose_sound.clicked.connect(self._choose_sound)
        sound_row.addWidget(choose_sound)
        clear_sound = QPushButton("System sound")
        clear_sound.setObjectName("ghost")
        clear_sound.clicked.connect(self._clear_sound)
        sound_row.addWidget(clear_sound)
        sound_card.body().addLayout(sound_row)

        sound_duration_row = QHBoxLayout()
        sound_duration_label = QLabel("Play sound for")
        sound_duration_label.setObjectName("muted")
        sound_duration_row.addWidget(sound_duration_label)
        self._sound_duration = QSpinBox()
        self._sound_duration.setRange(1, 3_600)
        self._sound_duration.setValue(
            max(1, min(3_600, int(settings.get("timer_sound_duration_seconds", 30))))
        )
        self._sound_duration.setSuffix(" seconds")
        self._sound_duration.setFixedWidth(130)
        self._sound_duration.valueChanged.connect(
            lambda seconds: self._settings.set("timer_sound_duration_seconds", seconds)
        )
        sound_duration_row.addWidget(self._sound_duration)
        sound_duration_row.addStretch(1)
        sound_card.body().addLayout(sound_duration_row)
        root.addWidget(sound_card)

        # Scrollable list of timer panels.
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self._list_host = QWidget()
        self._list_layout = QVBoxLayout(self._list_host)
        self._list_layout.setContentsMargins(0, 0, 4, 0)
        self._list_layout.setSpacing(12)
        self._list_layout.addStretch(1)
        scroll.setWidget(self._list_host)
        root.addWidget(scroll, 1)

        footer = QHBoxLayout()
        footer.addStretch(1)
        add_btn = QPushButton("＋  Add timer")
        add_btn.setObjectName("primary")
        add_btn.setMinimumHeight(40)
        add_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        add_btn.clicked.connect(self._add_timer)
        footer.addWidget(add_btn)
        root.addLayout(footer)

        settings.changed.connect(self._on_setting_changed)

        # Seed with the service handed in by MainWindow as the first timer.
        self._add_timer(existing_service=service)

    def _add_timer(self, existing_service: TimerService | None = None) -> None:
        service = existing_service or TimerService(self)
        index = self._next_index
        self._next_index += 1
        label = f"Timer {index}"
        panel = TimerPanel(
            service,
            self._settings,
            self._theme,
            label=label,
            on_remove=self._remove_panel,
            parent=self._list_host,
        )
        # Always allow remove when more than one; first panel also removable after second exists.
        self._panels.append(panel)
        self._list_layout.insertWidget(self._list_layout.count() - 1, panel)
        self._update_remove_buttons()

    def _remove_panel(self, panel: TimerPanel) -> None:
        if len(self._panels) <= 1:
            return
        if panel in self._panels:
            self._panels.remove(panel)
        panel.setParent(None)
        panel.deleteLater()
        self._update_remove_buttons()

    def _update_remove_buttons(self) -> None:
        allow = len(self._panels) > 1
        for panel in self._panels:
            panel.set_remove_visible(allow)

    def toggle(self) -> None:
        """Global Space shortcut drives the first timer."""
        if self._panels:
            self._panels[0].toggle()

    def stop_sound(self) -> None:
        """Stop audio on every timer panel (tray menu / global action)."""
        for panel in self._panels:
            panel.stop_sound()

    # --- shared sound helpers -------------------------------------------------
    def _choose_sound(self) -> None:
        for panel in self._panels:
            panel.stop_sound()
        current_path = str(self._settings.get("timer_sound_path", ""))
        selected, _ = QFileDialog.getOpenFileName(
            self,
            "Choose timer music",
            str(Path(current_path).expanduser().parent) if current_path else str(Path.home()),
            "Audio files (*.mp3 *.wav *.ogg *.flac *.m4a *.aac *.opus);;All files (*)",
        )
        if selected:
            self._settings.update(
                {
                    "timer_sound_id": CUSTOM_SOUND_ID,
                    "timer_sound_path": str(Path(selected).expanduser().resolve()),
                }
            )

    def _clear_sound(self) -> None:
        for panel in self._panels:
            panel.stop_sound()
        self._settings.update(
            {
                "timer_sound_id": SYSTEM_SOUND_ID,
                "timer_sound_path": "",
            }
        )

    def _refresh_sound_choice(self) -> None:
        sound_id = str(self._settings.get("timer_sound_id") or "")
        sound_path = str(self._settings.get("timer_sound_path") or "")
        if not sound_id:
            sound_id = CUSTOM_SOUND_ID if sound_path else SYSTEM_SOUND_ID
        self._sound_choice.blockSignals(True)
        self._sound_choice.clear()
        self._sound_choice.addItem("System sound", SYSTEM_SOUND_ID)
        for sound in BUILTIN_SOUNDS:
            self._sound_choice.addItem(sound[0], sound[1])
        if sound_path or sound_id == CUSTOM_SOUND_ID:
            name = Path(sound_path).name or "missing file"
            self._sound_choice.addItem(f"Custom: {name}", CUSTOM_SOUND_ID)
        selected_index = self._sound_choice.findData(sound_id)
        if selected_index < 0:
            self._sound_choice.addItem(f"Unavailable sound ({sound_id})", sound_id)
            selected_index = self._sound_choice.count() - 1
        self._sound_choice.setCurrentIndex(selected_index)
        self._sound_choice.setToolTip(sound_path)
        self._sound_choice.blockSignals(False)

    def _on_sound_choice_changed(self, index: int) -> None:
        choice = self._sound_choice.itemData(index)
        if choice:
            for panel in self._panels:
                panel.stop_sound()
            self._settings.set("timer_sound_id", str(choice))

    def _on_setting_changed(self, key: str, _value: object) -> None:
        if key in {"timer_sound_id", "timer_sound_path"}:
            self._refresh_sound_choice()
        if key == "timer_sound_duration_seconds":
            try:
                self._sound_duration.setValue(max(1, min(3_600, int(_value))))
            except (TypeError, ValueError):
                pass
