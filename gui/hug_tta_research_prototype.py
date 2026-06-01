#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Research-prototype GUI mock-up for HUG-TTA landslide detection.

The script is intentionally front-end only. It opens a PyQt5 interface when
PyQt5 is available and can also render a static paper screenshot with Pillow.
"""

from __future__ import annotations

import argparse
import os
import sys
import textwrap
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_OVERLAY = SCRIPT_DIR / "assets" / "shaoguan_hug_tta_overlay.png"
DEFAULT_SCREENSHOT = SCRIPT_DIR / "screenshots" / "hug_tta_gui_light.png"

INITIAL_LOGS = [
    "[INFO] Loading UAV Orthomosaic (12cm GSD)...",
    "[INFO] Applying Geomorphic Low-Pass Filter (Scale=384)...",
    "[INFO] Running HUG-TTA optimization...",
    "[INFO] Scene processing completed in 45.2 seconds.",
]

RUN_LOGS = [
    "[INFO] Initializing Stage-I zero-shot screening queue...",
    "[INFO] Allocating tiles across dual RTX 4090 GPUs...",
    "[INFO] Updating test-time statistics under uncertainty gate T_unc=0.08...",
    "[INFO] Applying connected-component filtering (min area=1000 px / 14.4 m\u00b2)...",
    "[INFO] Export-ready raster overlay prepared for visual inspection.",
]


def _load_font(size: int, bold: bool = False, mono: bool = False):
    from PIL import ImageFont

    candidates = []
    if mono:
        candidates.extend(
            [
                r"C:\Windows\Fonts\consola.ttf",
                r"C:\Windows\Fonts\cour.ttf",
            ]
        )
    elif bold:
        candidates.extend(
            [
                r"C:\Windows\Fonts\arialbd.ttf",
                r"C:\Windows\Fonts\segoeuib.ttf",
            ]
        )
    else:
        candidates.extend(
            [
                r"C:\Windows\Fonts\arial.ttf",
                r"C:\Windows\Fonts\segoeui.ttf",
            ]
        )
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size=size)
    return ImageFont.load_default()


def _fit_image(image, box):
    from PIL import Image

    x0, y0, x1, y1 = box
    target_w = x1 - x0
    target_h = y1 - y0
    image = image.convert("RGB")
    image.thumbnail((target_w, target_h), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (target_w, target_h), "#e5e8ea")
    px = (target_w - image.width) // 2
    py = (target_h - image.height) // 2
    canvas.paste(image, (px, py))
    return canvas


def render_static_screenshot(overlay_path: Path, screenshot_path: Path) -> None:
    """Render a deterministic screenshot without requiring PyQt5."""

    from PIL import Image, ImageDraw

    width, height = 1440, 900
    bg = "#eef0f2"
    panel = "#f8f9fa"
    panel_alt = "#ffffff"
    stroke = "#c8cfd6"
    ink = "#202833"
    muted = "#5b6673"
    blue = "#375a7f"
    green = "#627a63"
    console_bg = "#1f252b"
    console_fg = "#d7dde2"

    im = Image.new("RGB", (width, height), bg)
    draw = ImageDraw.Draw(im)
    font_title = _load_font(22, bold=True)
    font_h = _load_font(16, bold=True)
    font = _load_font(14)
    font_small = _load_font(12)
    font_mono = _load_font(11, mono=True)

    def rect(box, fill=panel, outline=stroke, width_px=1):
        draw.rectangle(box, fill=fill, outline=outline, width=width_px)

    def label(x, y, text, font_obj=font, color=ink):
        draw.text((x, y), text, fill=color, font=font_obj)

    # Header
    rect((0, 0, width, 58), fill="#ffffff", outline="#d9dee3")
    label(26, 16, "HUG-TTA Landslide Detection Research Prototype", font_title, ink)
    label(1025, 20, "Python / PyQt5 front-end mock-up", font_small, muted)

    # Left panel
    left = (24, 82, 344, 850)
    rect(left, fill=panel_alt)
    label(44, 104, "Control & Parameters", font_h)

    y = 146
    label(44, y, "Hardware Status", font_small, muted)
    rect((44, y + 22, 324, y + 58), fill="#eef4f7")
    label(58, y + 32, "Compute Node: Dual NVIDIA RTX 4090 GPUs", font_small, blue)

    y += 90
    label(44, y, "Pipeline Selection", font_small, muted)
    rect((44, y + 24, 324, y + 62), fill="#e8edf2", outline="#9dadbd")
    label(58, y + 34, "Stage I: Zero-Shot Screening", font)
    rect((44, y + 70, 324, y + 108), fill="#ffffff")
    label(58, y + 80, "Stage II: Few-Shot Refinement", font)

    y += 150
    label(44, y, "Target Scale", font_small, muted)
    rect((198, y - 4, 324, y + 28), fill="#ffffff")
    label(214, y + 4, "384", font)
    draw.line((44, y + 52, 324, y + 52), fill="#b6c0c8", width=4)
    draw.rectangle((187, y + 43, 199, y + 61), fill=blue)

    y += 88
    label(44, y, "Uncertainty Gate (T_unc)", font_small, muted)
    rect((198, y - 4, 324, y + 28), fill="#ffffff")
    label(214, y + 4, "0.08", font)
    draw.line((44, y + 52, 324, y + 52), fill="#b6c0c8", width=4)
    draw.rectangle((74, y + 43, 86, y + 61), fill=blue)

    y += 88
    label(44, y, "Area Filter", font_small, muted)
    rect((198, y - 4, 324, y + 28), fill="#ffffff")
    label(214, y + 4, "1000 px", font)
    label(44, y + 38, "Physical area at 0.12 m GSD: 14.4 m\u00b2", font_small, muted)

    rect((44, 746, 324, 800), fill=blue, outline="#284563")
    label(78, 763, "Run HUG-TTA Inference", _load_font(15, bold=True), "#ffffff")

    # Center visualization panel
    center = (374, 82, 1018, 680)
    rect(center, fill=panel_alt)
    label(396, 104, "Visualization Canvas", font_h)
    label(724, 108, "UAV orthomosaic + Grad-CAM heatmap", font_small, muted)
    image_box = (404, 142, 988, 626)
    rect(image_box, fill="#e5e8ea", outline="#aeb7bf")
    if overlay_path.exists():
        overlay = Image.open(overlay_path)
        fitted = _fit_image(overlay, image_box)
        im.paste(fitted, (image_box[0], image_box[1]))
    else:
        label(555, 372, "Matplotlib / image viewer placeholder", font, muted)
    rect((404, 626, 988, 656), fill="#f1f3f5")
    label(420, 634, "Layer stack: RGB orthomosaic | HUG-TTA response | connected components", font_small, muted)

    # Right console panel
    right = (1044, 82, 1416, 850)
    rect(right, fill=panel_alt)
    label(1066, 104, "Console & Logging", font_h)
    label(1066, 132, "Read-only execution trace", font_small, muted)
    console = (1066, 166, 1394, 808)
    rect(console, fill=console_bg, outline="#15191d")
    log_y = 186
    for line in INITIAL_LOGS + RUN_LOGS[:2]:
        wrapped = textwrap.wrap(line, width=48, subsequent_indent="      ")
        for part in wrapped:
            draw.text((1084, log_y), part, fill=console_fg, font=font_mono)
            log_y += 20
        log_y += 8
    label(1070, 824, "Status: ready for figure capture", font_small, green)

    screenshot_path.parent.mkdir(parents=True, exist_ok=True)
    im.save(screenshot_path)
    print(f"[INFO] Static GUI screenshot written to {screenshot_path}")


def build_pyqt_app(overlay_path: Path, screenshot_path: Path | None = None, theme: str = "light") -> int:
    from PyQt5.QtCore import Qt, QTimer
    from PyQt5.QtGui import QFont, QPixmap
    from PyQt5.QtWidgets import (
        QApplication,
        QComboBox,
        QDoubleSpinBox,
        QFrame,
        QGroupBox,
        QHBoxLayout,
        QLabel,
        QMainWindow,
        QPushButton,
        QSlider,
        QSpinBox,
        QTextEdit,
        QVBoxLayout,
        QWidget,
    )

    class ImagePanel(QFrame):
        def __init__(self, image_path: Path) -> None:
            super().__init__()
            self.image_path = image_path
            self.pixmap = QPixmap(str(image_path)) if image_path.exists() else QPixmap()
            self.setObjectName("canvasFrame")
            layout = QVBoxLayout(self)
            layout.setContentsMargins(20, 16, 20, 20)
            layout.setSpacing(10)

            top = QHBoxLayout()
            title = QLabel("Visualization Canvas")
            title.setObjectName("sectionTitle")
            subtitle = QLabel("UAV orthomosaic overlaid with Grad-CAM heatmap")
            subtitle.setObjectName("mutedLabel")
            top.addWidget(title)
            top.addStretch(1)
            top.addWidget(subtitle)
            layout.addLayout(top)

            self.image_label = QLabel()
            self.image_label.setObjectName("imageViewport")
            self.image_label.setAlignment(Qt.AlignCenter)
            self.image_label.setMinimumSize(560, 470)
            self.image_label.setText("Matplotlib / image viewer placeholder")
            layout.addWidget(self.image_label, 1)

            footer = QLabel("Layer stack: RGB orthomosaic | HUG-TTA response | connected components")
            footer.setObjectName("canvasFooter")
            layout.addWidget(footer)
            self.update_pixmap()

        def resizeEvent(self, event):  # noqa: N802 - Qt API name
            super().resizeEvent(event)
            self.update_pixmap()

        def update_pixmap(self) -> None:
            if not self.pixmap.isNull():
                scaled = self.pixmap.scaled(
                    self.image_label.size(),
                    Qt.KeepAspectRatio,
                    Qt.SmoothTransformation,
                )
                self.image_label.setPixmap(scaled)

    class MainWindow(QMainWindow):
        def __init__(self) -> None:
            super().__init__()
            self.setWindowTitle("HUG-TTA Landslide Detection Research Prototype")
            self.resize(1440, 900)
            self.setMinimumSize(1220, 760)

            root = QWidget()
            outer = QVBoxLayout(root)
            outer.setContentsMargins(18, 16, 18, 16)
            outer.setSpacing(16)

            header = QHBoxLayout()
            title = QLabel("HUG-TTA Landslide Detection Research Prototype")
            title.setObjectName("windowTitle")
            badge = QLabel("Python / PyQt5 front-end mock-up")
            badge.setObjectName("mutedLabel")
            header.addWidget(title)
            header.addStretch(1)
            header.addWidget(badge)
            outer.addLayout(header)

            body = QHBoxLayout()
            body.setSpacing(16)
            outer.addLayout(body, 1)

            control = QFrame()
            control.setObjectName("panel")
            control.setFixedWidth(320)
            control_layout = QVBoxLayout(control)
            control_layout.setContentsMargins(20, 18, 20, 18)
            control_layout.setSpacing(14)

            control_title = QLabel("Control & Parameters")
            control_title.setObjectName("sectionTitle")
            control_layout.addWidget(control_title)

            hardware = QLabel("Compute Node: Dual NVIDIA RTX 4090 GPUs")
            hardware.setObjectName("hardwareLabel")
            hardware_group = self._group("Hardware Status", hardware)
            control_layout.addWidget(hardware_group)

            self.stage = QComboBox()
            self.stage.addItems(["Stage I: Zero-Shot Screening", "Stage II: Few-Shot Refinement"])
            control_layout.addWidget(self._group("Pipeline Selection", self.stage))

            self.scale_spin = QSpinBox()
            self.scale_spin.setRange(128, 1024)
            self.scale_spin.setSingleStep(32)
            self.scale_spin.setValue(384)
            self.scale_slider = QSlider(Qt.Horizontal)
            self.scale_slider.setRange(128, 1024)
            self.scale_slider.setSingleStep(32)
            self.scale_slider.setValue(384)
            self.scale_slider.valueChanged.connect(self.scale_spin.setValue)
            self.scale_spin.valueChanged.connect(self.scale_slider.setValue)
            control_layout.addWidget(self._group("Target Scale", self._stack(self.scale_spin, self.scale_slider)))

            self.unc_spin = QDoubleSpinBox()
            self.unc_spin.setRange(0.00, 0.50)
            self.unc_spin.setDecimals(2)
            self.unc_spin.setSingleStep(0.01)
            self.unc_spin.setValue(0.08)
            self.unc_slider = QSlider(Qt.Horizontal)
            self.unc_slider.setRange(0, 50)
            self.unc_slider.setValue(8)
            self.unc_slider.valueChanged.connect(lambda v: self.unc_spin.setValue(v / 100.0))
            self.unc_spin.valueChanged.connect(lambda v: self.unc_slider.setValue(int(round(v * 100))))
            control_layout.addWidget(self._group("Uncertainty Gate (T_unc)", self._stack(self.unc_spin, self.unc_slider)))

            self.area_spin = QSpinBox()
            self.area_spin.setRange(0, 100000)
            self.area_spin.setSingleStep(100)
            self.area_spin.setValue(1000)
            self.area_spin.setSuffix(" px")
            area_note = QLabel("Physical area at 0.12 m GSD: 14.4 m\u00b2")
            area_note.setObjectName("mutedLabel")
            control_layout.addWidget(self._group("Area Filter", self._stack(self.area_spin, area_note)))

            control_layout.addStretch(1)
            run = QPushButton("Run HUG-TTA Inference")
            run.setObjectName("runButton")
            run.clicked.connect(self.run_mock_inference)
            control_layout.addWidget(run)

            body.addWidget(control)
            body.addWidget(ImagePanel(overlay_path), 1)

            right = QFrame()
            right.setObjectName("panel")
            right.setFixedWidth(372)
            right_layout = QVBoxLayout(right)
            right_layout.setContentsMargins(20, 18, 20, 18)
            right_layout.setSpacing(12)
            console_title = QLabel("Console & Logging")
            console_title.setObjectName("sectionTitle")
            right_layout.addWidget(console_title)
            console_subtitle = QLabel("Read-only execution trace")
            console_subtitle.setObjectName("mutedLabel")
            right_layout.addWidget(console_subtitle)
            self.console = QTextEdit()
            self.console.setReadOnly(True)
            self.console.setObjectName("console")
            self.console.setPlainText("\\n".join(INITIAL_LOGS))
            right_layout.addWidget(self.console, 1)
            status = QLabel("Status: ready for figure capture")
            status.setObjectName("statusLabel")
            right_layout.addWidget(status)
            body.addWidget(right)

            self.setCentralWidget(root)

        def _group(self, title: str, widget: QWidget) -> QGroupBox:
            group = QGroupBox(title)
            layout = QVBoxLayout(group)
            layout.setContentsMargins(12, 14, 12, 12)
            layout.setSpacing(8)
            layout.addWidget(widget)
            return group

        def _stack(self, *widgets: QWidget) -> QWidget:
            wrapper = QWidget()
            layout = QVBoxLayout(wrapper)
            layout.setContentsMargins(0, 0, 0, 0)
            layout.setSpacing(8)
            for widget in widgets:
                layout.addWidget(widget)
            return wrapper

        def append_log(self, line: str) -> None:
            self.console.append(line)
            self.console.verticalScrollBar().setValue(self.console.verticalScrollBar().maximum())

        def run_mock_inference(self) -> None:
            for i, line in enumerate(RUN_LOGS):
                QTimer.singleShot(450 * (i + 1), lambda msg=line: self.append_log(msg))

    app = QApplication(sys.argv[:1])
    app.setFont(QFont("Arial", 9))
    if theme != "light":
        print("[WARN] Only the light academic theme is implemented; using light.")
    app.setStyleSheet(LIGHT_QSS)
    window = MainWindow()
    window.show()

    if screenshot_path is not None:
        screenshot_path.parent.mkdir(parents=True, exist_ok=True)

        def grab_and_exit() -> None:
            pixmap = window.grab()
            pixmap.save(str(screenshot_path), "PNG")
            print(f"[INFO] PyQt5 GUI screenshot written to {screenshot_path}")
            app.quit()

        QTimer.singleShot(800, grab_and_exit)

    return app.exec_()


LIGHT_QSS = """
QWidget {
    background: #eef0f2;
    color: #202833;
}
QLabel#windowTitle {
    font-size: 22px;
    font-weight: 700;
}
QLabel#sectionTitle {
    font-size: 16px;
    font-weight: 700;
}
QLabel#mutedLabel {
    color: #5b6673;
    font-size: 12px;
}
QLabel#hardwareLabel {
    color: #375a7f;
    background: #eef4f7;
    border: 1px solid #ccd7df;
    padding: 8px;
}
QLabel#statusLabel {
    color: #627a63;
}
QFrame#panel, QFrame#canvasFrame {
    background: #ffffff;
    border: 1px solid #c8cfd6;
}
QLabel#imageViewport {
    background: #e5e8ea;
    border: 1px solid #aeb7bf;
}
QLabel#canvasFooter {
    background: #f1f3f5;
    color: #5b6673;
    padding: 7px;
}
QGroupBox {
    background: #f8f9fa;
    border: 1px solid #d1d7dd;
    margin-top: 10px;
    font-weight: 600;
    color: #33404d;
}
QGroupBox::title {
    subcontrol-origin: margin;
    left: 8px;
    padding: 0 4px;
}
QComboBox, QSpinBox, QDoubleSpinBox {
    background: #ffffff;
    border: 1px solid #bfc7cf;
    padding: 5px;
}
QSlider::groove:horizontal {
    height: 4px;
    background: #b6c0c8;
}
QSlider::handle:horizontal {
    background: #375a7f;
    width: 12px;
    margin: -7px 0;
}
QPushButton#runButton {
    background: #375a7f;
    color: white;
    border: 1px solid #284563;
    padding: 14px;
    font-weight: 700;
}
QPushButton#runButton:hover {
    background: #42698f;
}
QTextEdit#console {
    background: #1f252b;
    color: #d7dde2;
    border: 1px solid #15191d;
    font-family: Consolas, Courier New, monospace;
    font-size: 12px;
}
"""


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Render or open the HUG-TTA PyQt5 research GUI mock-up.")
    parser.add_argument("--overlay", type=Path, default=DEFAULT_OVERLAY, help="Path to the heatmap overlay image.")
    parser.add_argument("--screenshot", type=Path, default=None, help="Save a screenshot and exit.")
    parser.add_argument("--theme", default="light", choices=["light"], help="GUI theme.")
    parser.add_argument(
        "--static-only",
        action="store_true",
        help="Render the screenshot with Pillow instead of launching PyQt5.",
    )
    parser.add_argument(
        "--live-screenshot",
        action="store_true",
        help="Capture the live PyQt5 window instead of the deterministic paper renderer.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    overlay_path = args.overlay.resolve()
    screenshot_path = (args.screenshot or DEFAULT_SCREENSHOT).resolve() if args.screenshot else None

    if args.static_only or (screenshot_path is not None and not args.live_screenshot):
        render_static_screenshot(overlay_path, screenshot_path or DEFAULT_SCREENSHOT.resolve())
        return 0

    try:
        import PyQt5  # noqa: F401
    except Exception as exc:
        if screenshot_path is not None:
            print(f"[WARN] PyQt5 unavailable ({exc}); rendering static screenshot fallback.")
            render_static_screenshot(overlay_path, screenshot_path)
            return 0
        print("PyQt5 is required to open the live GUI. For a paper screenshot, run with --screenshot or --static-only.")
        return 1

    if screenshot_path is not None:
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    return build_pyqt_app(overlay_path, screenshot_path=screenshot_path, theme=args.theme)


if __name__ == "__main__":
    raise SystemExit(main())
