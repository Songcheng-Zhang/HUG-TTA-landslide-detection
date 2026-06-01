#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Compose Figure 10: software architecture and research-prototype GUI."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


FIGURE_DIR = Path(__file__).resolve().parent
CG_DIR = FIGURE_DIR.parent
GUI_SCRIPT = CG_DIR / "gui" / "hug_tta_research_prototype.py"
DEFAULT_SCREENSHOT = CG_DIR / "gui" / "screenshots" / "hug_tta_gui_light.png"
DEFAULT_OUTPUT = FIGURE_DIR / "figure10_software_implementation.png"
DEFAULT_PDF = FIGURE_DIR / "figure10_software_implementation.pdf"


def load_font(size: int, bold: bool = False, mono: bool = False):
    candidates = []
    if mono:
        candidates.extend([r"C:\Windows\Fonts\consola.ttf", r"C:\Windows\Fonts\cour.ttf"])
    elif bold:
        candidates.extend([r"C:\Windows\Fonts\arialbd.ttf", r"C:\Windows\Fonts\segoeuib.ttf"])
    else:
        candidates.extend([r"C:\Windows\Fonts\arial.ttf", r"C:\Windows\Fonts\segoeui.ttf"])
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size=size)
    return ImageFont.load_default()


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font, max_width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        test = f"{current} {word}".strip()
        if draw.textbbox((0, 0), test, font=font)[2] <= max_width:
            current = test
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_centered(draw, box, text, font, fill="#202833", line_gap=8):
    x0, y0, x1, y1 = box
    max_width = x1 - x0 - 28
    lines = wrap_text(draw, text, font, max_width)
    heights = [draw.textbbox((0, 0), line, font=font)[3] for line in lines]
    total = sum(heights) + line_gap * (len(lines) - 1)
    y = y0 + (y1 - y0 - total) / 2
    for line, h in zip(lines, heights):
        bbox = draw.textbbox((0, 0), line, font=font)
        x = x0 + (x1 - x0 - (bbox[2] - bbox[0])) / 2
        draw.text((x, y), line, fill=fill, font=font)
        y += h + line_gap


def draw_arrow(draw, start, end, color="#50749a", width=8):
    x0, y0 = start
    x1, y1 = end
    draw.line((x0, y0, x1, y1), fill=color, width=width)
    head = 22
    draw.polygon([(x1, y1), (x1 - head, y1 - head // 2), (x1 - head, y1 + head // 2)], fill=color)


def ensure_screenshot(python_exe: str, screenshot: Path) -> None:
    if screenshot.exists() and screenshot.stat().st_size > 10000:
        return
    cmd = [
        python_exe,
        str(GUI_SCRIPT),
        "--screenshot",
        str(screenshot),
        "--static-only",
    ]
    subprocess.run(cmd, check=True, cwd=str(CG_DIR.parent))


def compose_figure(screenshot: Path, output: Path, pdf_output: Path | None = None) -> None:
    width = 2400
    top_h = 780
    gap = 70
    margin = 90
    bg = "#ffffff"
    stroke = "#b7c1cb"
    ink = "#202833"
    muted = "#5b6673"
    blue = "#476f9f"
    light_blue = "#e9f0f6"
    gray = "#f2f4f6"

    gui = Image.open(screenshot).convert("RGB")
    gui_w = width - 2 * margin
    gui_h = int(gui.height * gui_w / gui.width)
    height = top_h + gap + gui_h + margin
    fig = Image.new("RGB", (width, height), bg)
    draw = ImageDraw.Draw(fig)

    font_panel = load_font(42, bold=True)
    font_title = load_font(38, bold=True)
    font_box = load_font(30, bold=True)
    font_small = load_font(24)
    font_mono = load_font(22, mono=True)

    # Panel (a)
    draw.text((margin, 48), "(a)", fill=ink, font=font_panel)
    draw.text((margin + 78, 54), "System Architecture & Data Flow", fill=ink, font=font_title)
    draw.line((margin, 118, width - margin, 118), fill="#d9dee3", width=3)

    y0, y1 = 210, 610
    input_box = (margin + 20, y0, margin + 520, y1)
    engine_box = (margin + 790, y0 - 35, margin + 1510, y1 + 45)
    output_box = (margin + 1740, y0, margin + 2220, y1)

    for box, fill in [(input_box, gray), (engine_box, light_blue), (output_box, gray)]:
        draw.rectangle(box, fill=fill, outline=stroke, width=4)

    draw_centered(draw, (input_box[0] + 20, input_box[1] + 70, input_box[2] - 20, input_box[3] - 40),
                  "Input: UAV DOM (RGB + Alpha)", font_box)
    draw.text((input_box[0] + 36, input_box[3] - 82), "12 cm GSD orthomosaic", fill=muted, font=font_small)

    draw_centered(draw, (engine_box[0] + 20, engine_box[1] + 24, engine_box[2] - 20, engine_box[1] + 105),
                  "Compute Engine", font_box)
    draw.text((engine_box[0] + 205, engine_box[1] + 112), "Dual RTX 4090", fill=blue, font=font_small)
    stage1 = (engine_box[0] + 55, engine_box[1] + 165, engine_box[2] - 55, engine_box[1] + 275)
    stage2 = (engine_box[0] + 55, engine_box[1] + 310, engine_box[2] - 55, engine_box[1] + 420)
    draw.rectangle(stage1, fill="#ffffff", outline="#9db0c3", width=3)
    draw.rectangle(stage2, fill="#ffffff", outline="#9db0c3", width=3)
    draw_centered(draw, stage1, "Stage I: Zero-Shot Screening", font_small)
    draw_centered(draw, stage2, "Stage II: Few-Shot Refinement", font_small)
    draw.text((engine_box[0] + 80, engine_box[3] - 42), "Scale alignment | HUG-TTA | area filtering",
              fill=muted, font=font_mono)

    draw_centered(draw, (output_box[0] + 20, output_box[1] + 68, output_box[2] - 20, output_box[3] - 36),
                  "Output: Landslide Inventory", font_box)
    draw.text((output_box[0] + 82, output_box[3] - 82), "GeoTIFF / SHP", fill=muted, font=font_small)

    draw_arrow(draw, (input_box[2] + 45, (y0 + y1) // 2), (engine_box[0] - 45, (y0 + y1) // 2))
    draw_arrow(draw, (engine_box[2] + 45, (y0 + y1) // 2), (output_box[0] - 45, (y0 + y1) // 2))

    # Panel (b)
    panel_b_y = top_h + gap - 10
    draw.text((margin, panel_b_y), "(b)", fill=ink, font=font_panel)
    draw.text((margin + 78, panel_b_y + 6), "Research Prototype GUI", fill=ink, font=font_title)
    draw.line((margin, panel_b_y + 70, width - margin, panel_b_y + 70), fill="#d9dee3", width=3)

    gui = gui.resize((gui_w, gui_h), Image.Resampling.LANCZOS)
    gui_y = panel_b_y + 105
    draw.rectangle((margin - 2, gui_y - 2, margin + gui_w + 2, gui_y + gui_h + 2),
                   fill="#ffffff", outline="#c8cfd6", width=4)
    fig.paste(gui, (margin, gui_y))

    output.parent.mkdir(parents=True, exist_ok=True)
    fig.save(output)
    print(f"[INFO] Figure 10 PNG written to {output}")
    if pdf_output is not None:
        pdf_output.parent.mkdir(parents=True, exist_ok=True)
        fig.save(pdf_output, "PDF", resolution=300.0)
        print(f"[INFO] Figure 10 PDF written to {pdf_output}")


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Compose Figure 10 for the C&G manuscript.")
    parser.add_argument("--screenshot", type=Path, default=DEFAULT_SCREENSHOT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--pdf", type=Path, default=DEFAULT_PDF)
    parser.add_argument("--python", default=sys.executable)
    parser.add_argument("--skip-pdf", action="store_true")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    screenshot = args.screenshot.resolve()
    output = args.output.resolve()
    pdf = None if args.skip_pdf else args.pdf.resolve()
    ensure_screenshot(args.python, screenshot)
    compose_figure(screenshot, output, pdf)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
