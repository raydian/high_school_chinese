from __future__ import annotations

import math
from pathlib import Path

import pdfplumber


ROOT = Path("/Users/yxy/document/jay/high_school_chinese")
SOURCE_PDF = ROOT / "原始资料/普通高中教科书·语文必修 上册.pdf"
OUTPUT_MD = ROOT / "output/markdown/普通高中教科书·语文必修 上册.md"


def group_words_into_lines(words: list[dict], tolerance: float = 3.0) -> list[dict]:
    lines: list[dict] = []
    for word in words:
        top = float(word["top"])
        for line in lines:
            if abs(line["top"] - top) <= tolerance:
                line["words"].append(word)
                line["top"] = (line["top"] + top) / 2
                break
        else:
            lines.append({"top": top, "words": [word]})

    lines.sort(key=lambda item: item["top"])
    return lines


def render_line(words: list[dict]) -> str:
    parts: list[str] = []
    previous_x1 = 0.0
    for index, word in enumerate(sorted(words, key=lambda item: float(item["x0"]))):
        x0 = float(word["x0"])
        if index == 0:
            spaces = max(0, round(x0 / 8))
        else:
            spaces = max(1, round((x0 - previous_x1) / 8))
        parts.append(" " * min(spaces, 40))
        parts.append(word["text"])
        previous_x1 = float(word["x1"])
    return "".join(parts).rstrip()


def build_page_lines(page) -> list[dict]:
    words = page.extract_words(
        x_tolerance=1.5,
        y_tolerance=2,
        keep_blank_chars=False,
        use_text_flow=True,
    )
    grouped = group_words_into_lines(words)

    rendered: list[dict] = []
    previous_top: float | None = None
    for line in grouped:
        top = float(line["top"])
        if previous_top is not None and top - previous_top > 22:
            rendered.append({"kind": "blank", "top": previous_top + 0.1, "text": ""})
        text = render_line(line["words"])
        if text:
            rendered.append({"kind": "text", "top": top, "text": text})
        previous_top = top
    return rendered


def image_note(image: dict, page_number: int) -> str:
    return (
        f"> [图片说明] 源文件：`原始资料/普通高中教科书·语文必修 上册.pdf`，"
        f"第 {page_number} 页，位置 x0={image['x0']:.2f}, y0={image['y0']:.2f}, "
        f"x1={image['x1']:.2f}, y1={image['y1']:.2f}，原始尺寸 {image['srcsize'][0]}x{image['srcsize'][1]}"
    )


def keep_image(image: dict) -> bool:
    width = float(image["width"])
    height = float(image["height"])
    if width < 24 or height < 24:
        return False
    if width * height < 2500:
        return False
    return True


def merge_page_content(page) -> list[str]:
    entries = build_page_lines(page)
    images = sorted(
        (image for image in page.images if keep_image(image)),
        key=lambda item: float(item["top"]),
    )

    merged: list[str] = []
    line_index = 0

    for image in images:
        image_top = float(image["top"])
        while line_index < len(entries) and float(entries[line_index]["top"]) <= image_top:
            merged.append(entries[line_index]["text"])
            line_index += 1
        merged.append(image_note(image, page.page_number))
        merged.append("")

    while line_index < len(entries):
        merged.append(entries[line_index]["text"])
        line_index += 1

    cleaned: list[str] = []
    blank_run = 0
    for line in merged:
        if line.strip():
            cleaned.append(line.rstrip())
            blank_run = 0
        else:
            blank_run += 1
            if blank_run <= 2:
                cleaned.append("")

    while cleaned and cleaned[-1] == "":
        cleaned.pop()
    return cleaned


def convert_pdf() -> None:
    OUTPUT_MD.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# 普通高中教科书·语文必修 上册",
        "",
        f"- 源文件：`{SOURCE_PDF.relative_to(ROOT)}`",
        "- 转换说明：尽量保留分页、缩进、换行与版面层次；图片以文字方式标注其在源 PDF 中的位置。",
        "",
    ]

    with pdfplumber.open(SOURCE_PDF) as pdf:
        for page in pdf.pages:
            lines.append(f"## 第 {page.page_number} 页")
            lines.append("")
            page_lines = merge_page_content(page)
            if page_lines:
                lines.extend(page_lines)
            else:
                lines.append("> 本页未提取到可识别文字。")
            lines.append("")

    OUTPUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    convert_pdf()
