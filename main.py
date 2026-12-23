from PySide6.QtWidgets import (QApplication, QWidget, QFrame,
QSpinBox, QFormLayout, QPushButton, QSystemTrayIcon, QMenu,
QStyle)
from PySide6.QtCore import Qt, QTimer, QSettings
from PySide6.QtGui import QCursor, QIcon
from pynput.keyboard import GlobalHotKeys
from threading import Event

app = QApplication([])
app.setQuitOnLastWindowClosed(False)
window = QWidget()
outer_ring = QFrame(window)
ring = QFrame(window)
timer = QTimer()
hide_timer = QTimer()
beacon_requested = Event()
quit_requested = Event()
settings_window = QWidget()
duration_input = QSpinBox(settings_window)
layout = QFormLayout(settings_window)
size_input = QSpinBox(settings_window)
thickness_input = QSpinBox(settings_window)
settings = QSettings("Project Forge", "Cursor Beacon")
preview_button = QPushButton("Preview Beacon", settings_window)
reset_button = QPushButton("Restore Defaults", settings_window)
quit_button = QPushButton("Quit Cursor Beacon", settings_window)
tray = QSystemTrayIcon()
icon = QIcon.fromTheme("input-mouse")
tray_menu = QMenu()
locate_action = tray_menu.addAction("Locate Cursor")
settings_action = tray_menu.addAction("Settings")
quit_action = tray_menu.addAction("Quit")

def update_position():
    position = QCursor.pos()
    x = position.x()
    y = position.y()
    window_x = x - (window.width() // 2)
    window_y = y - (window.height() // 2)
    window.move(window_x, window_y)

def track_cursor():
    if window.isVisible():
        update_position()

def show_beacon():
    update_size()
    update_position()
    window.show()
    duration = duration_input.value()
    hide_timer.start(duration * 1000)

def on_hotkey():
    beacon_requested.set()

def check_hotkey():
    if beacon_requested.is_set():
        beacon_requested.clear()
        show_beacon()
    if quit_requested.is_set():
        app.quit()

def on_quit():
    quit_requested.set()

hotkeys = GlobalHotKeys({
    "<ctrl>+<alt>+b": on_hotkey,
    "<ctrl>+<alt>+q": on_quit
})

def update_size():
    size = size_input.value()
    window_size = size + 40
    thickness = thickness_input.value()
    outer_thickness = thickness + 6
    window.resize(window_size, window_size)
    ring.setGeometry(20, 20, size, size)
    outer_ring.setGeometry(17, 17, size+6, size+6)
    radius = size // 2
    outer_radius = (size + 6) // 2
    ring.setStyleSheet(f"""
        background: transparent;
        border: {thickness}px solid white;
        border-radius: {radius}px;
    """)
    outer_ring.setStyleSheet(f"""
        background: transparent;
        border: {outer_thickness}px solid black;
        border-radius: {outer_radius}px;
    """)

def save_settings():
    settings.setValue("duration", duration_input.value())
    settings.setValue("size", size_input.value())
    settings.setValue("thickness", thickness_input.value())

def reset_settings():
    duration_input.setValue(3)
    size_input.setValue(160)
    thickness_input.setValue(5)

if icon.isNull():
    icon = app.style().standardIcon(QStyle.StandardPixmap.SP_ComputerIcon)
tray.setIcon(icon)
tray.setToolTip("Cursor Beacon")
tray.show()
settings_window.setWindowTitle("Cursor Beacon Settings")
settings_window.resize(450, 350)
settings_window.setStyleSheet("font-size: 18pt;")
layout.setSpacing(20)
layout.setContentsMargins(24, 24, 24, 24)
layout.addRow("Display duration", duration_input)
layout.addRow("Beacon size", size_input)
layout.addRow("Ring thickness", thickness_input)
layout.addRow(preview_button)
layout.addRow(reset_button)
layout.addRow(quit_button)
if not QSystemTrayIcon.isSystemTrayAvailable():
    settings_window.show()
duration_input.setRange(1,10)
duration_input.setValue(settings.value("duration", 3, type=int))
duration_input.setSuffix(" seconds")
size_input.setRange(80, 400)
size_input.setValue(settings.value("size", 160, type=int))
size_input.setSuffix(" px")
thickness_input.setRange(2, 20)
thickness_input.setValue(settings.value("thickness", 5, type=int))
thickness_input.setSuffix(" px")
hotkeys.start()
tray.setContextMenu(tray_menu)
locate_action.triggered.connect(show_beacon)
settings_action.triggered.connect(settings_window.show)
quit_action.triggered.connect(app.quit)
preview_button.clicked.connect(show_beacon)
quit_button.clicked.connect(app.quit)
timer.timeout.connect(track_cursor)
timer.timeout.connect(check_hotkey)
reset_button.clicked.connect(reset_settings)
timer.start(16)
hide_timer.setSingleShot(True)
hide_timer.timeout.connect(window.hide)
window.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.WindowTransparentForInput)
window.setAttribute(Qt.WA_TranslucentBackground, True)
app.aboutToQuit.connect(save_settings)
app.exec()
hotkeys.stop()
