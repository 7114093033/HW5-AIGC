"""PPTX restyling utility: generate two distinct styles from an input deck."""
from __future__ import annotations

from pathlib import Path
from typing import Iterable, Tuple

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Pt


ROOT = Path(__file__).resolve().parent


def _iter_text_shapes(slide) -> Iterable:
    for shape in slide.shapes:
        if hasattr(shape, "text_frame") and shape.text_frame:
            yield shape


def _style_slide_background(slide, color: Tuple[int, int, int]):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(*color)


def _style_text(shape, font_name: str, font_size_pt: int, font_color: Tuple[int, int, int]):
    for paragraph in shape.text_frame.paragraphs:
        for run in paragraph.runs:
            run.font.name = font_name
            run.font.size = Pt(font_size_pt)
            run.font.color.rgb = RGBColor(*font_color)
        paragraph.space_after = Pt(6)
        paragraph.space_before = Pt(0)


def _add_footer(slide, text: str, font_name: str, font_size_pt: int, font_color: Tuple[int, int, int]):
    left = Pt(10)
    top = Pt(520)
    width = Pt(700)
    height = Pt(20)
    box = slide.shapes.add_textbox(left, top, width, height)
    p = box.text_frame.paragraphs[0]
    run = p.add_run()
    run.text = text
    run.font.name = font_name
    run.font.size = Pt(font_size_pt)
    run.font.color.rgb = RGBColor(*font_color)


def apply_style_dark_flat(src: Path, dst: Path) -> None:
    prs = Presentation(src)
    for slide in prs.slides:
        _style_slide_background(slide, (24, 30, 40))  # dark navy
        for shape in _iter_text_shapes(slide):
            _style_text(shape, font_name="Segoe UI Semibold", font_size_pt=22, font_color=(235, 242, 255))
        _add_footer(slide, "Style A · Dark Flat", "Segoe UI", 10, (180, 190, 205))
    prs.save(dst)


def apply_style_light_minimal(src: Path, dst: Path) -> None:
    prs = Presentation(src)
    for slide in prs.slides:
        _style_slide_background(slide, (248, 248, 248))  # near-white
        for shape in _iter_text_shapes(slide):
            _style_text(shape, font_name="Helvetica Neue", font_size_pt=18, font_color=(50, 60, 80))
        _add_footer(slide, "Style B · Light Minimal", "Helvetica Neue", 9, (90, 100, 120))
    prs.save(dst)


def redesign(input_path: Path, output_dir: Path | None = None) -> Tuple[Path, Path]:
    """Generate two styled copies of the input PPTX and return their paths."""
    input_path = Path(input_path)
    if output_dir is None:
        output_dir = input_path.parent
    output_dir.mkdir(parents=True, exist_ok=True)

    out_a = output_dir / "styleA.pptx"
    out_b = output_dir / "styleB.pptx"

    apply_style_dark_flat(input_path, out_a)
    apply_style_light_minimal(input_path, out_b)
    return out_a, out_b


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Redesign a PPTX into two styles.")
    parser.add_argument("input", type=Path, help="Path to source PPTX")
    parser.add_argument("--outdir", type=Path, default=None, help="Optional output directory")
    args = parser.parse_args()

    a, b = redesign(args.input, args.outdir)
    print("Generated:", a)
    print("Generated:", b)
