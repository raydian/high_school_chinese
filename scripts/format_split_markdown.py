from __future__ import annotations

from pathlib import Path
import re
import shutil


ROOT = Path("/Users/yxy/document/jay/high_school_chinese")
SOURCE_DIR = ROOT / "output/按单元拆分"
OUTPUT_DIR = ROOT / "output/按单元拆分-格式化"

POEM_FILES = {
    "第一单元-第1课-沁园春·长沙.md",
    "第一单元-第2课-立在地球边上放号.md",
    "第一单元-第2课-红烛.md",
    "第一单元-第2课-峨日朵雪峰之侧.md",
    "第一单元-第2课-致云雀.md",
    "第二单元-第6课-芣苢.md",
    "第二单元-第6课-插秧歌.md",
    "第三单元-第7课-短歌行.md",
    "第三单元-第7课-归园田居（其一）.md",
    "第三单元-第8课-梦游天姥吟留别.md",
    "第三单元-第8课-登高.md",
    "第三单元-第8课-琵琶行并序.md",
    "第三单元-第9课-念奴娇·赤壁怀古.md",
    "第三单元-第9课-永遇乐·京口北固亭怀古.md",
    "第三单元-第9课-声声慢（寻寻觅觅）.md",
    "第七单元-第16课-赤壁赋.md",
    "第七单元-第16课-登泰山记.md",
    "第八单元-古诗词诵读-静女.md",
    "第八单元-古诗词诵读-涉江采芙蓉.md",
    "第八单元-古诗词诵读-虞美人（春花秋月何时了）.md",
    "第八单元-古诗词诵读-鹊桥仙（纤云弄巧）.md",
}

HEADINGS_L2 = {
    "学习提示",
    "学习任务",
    "阅读指导",
    "活动提示",
    "古诗词诵读",
    "整本书阅读",
}


def is_page_marker(line: str) -> bool:
    return bool(re.match(r"^## 第 \d+ 页$", line))


def is_footer_noise(line: str) -> bool:
    compact = "".join(line.split())
    if re.fullmatch(r"[一二三四五六七八九十]+单元\d+", compact):
        return True
    if re.fullmatch(r"第[一二三四五六七八九十]+单元\d+", compact):
        return True
    if re.fullmatch(r"古诗词诵读\d+", compact):
        return True
    if re.fullmatch(r"\d+语文必修上册", compact):
        return True
    return False


def is_only_counter(line: str) -> bool:
    return bool(re.fullmatch(r"\d+", line.strip()))


def is_author_line(line: str) -> bool:
    text = line.strip()
    if not text or len(text) > 12:
        return False
    return bool(re.fullmatch(r"[A-Za-z\u4e00-\u9fff·《》“”‘’（）()—\s]+", text))


def is_note_line(line: str) -> bool:
    return bool(re.match(r"^[a-z]\s*(?:〔|选自)", line.strip()))


def is_inline_note_marker(line: str) -> bool:
    return bool(re.fullmatch(r"[a-z](?:\s+[a-z]){0,3}", line.strip()))


def is_image_note(line: str) -> bool:
    return line.startswith("> [图片说明]")


def is_subheading(line: str) -> bool:
    text = line.strip()
    return (
        text in HEADINGS_L2
        or bool(re.match(r"^附[一二三四五六七八九十]：", text))
        or bool(re.match(r"^任务\d+\s*[：:]", text))
        or text == "续表"
    )


def is_numbered_item(line: str) -> bool:
    text = line.strip()
    return bool(re.match(r"^\d+\.\s*", text)) or bool(re.match(r"^[①-⑩]", text))


def is_activity_heading(line: str) -> bool:
    text = line.strip()
    return bool(re.match(r"^[一二三四五六七八九十]\s{0,2}", text))


def normalize_space(text: str) -> str:
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"\s+([，。！？；：、）〕》”])", r"\1", text)
    text = re.sub(r"([（〔《“])\s+", r"\1", text)
    return text.strip()


def split_body_and_notes(lines: list[str]) -> tuple[list[str], list[str]]:
    body: list[str] = []
    note_lines: list[str] = []
    in_notes = False

    for raw in lines:
        line = raw.rstrip()
        stripped = line.strip()

        if is_page_marker(line) or is_footer_noise(line) or is_only_counter(line) or is_inline_note_marker(line):
            continue

        if is_note_line(line):
            in_notes = True
            note_lines.append(stripped)
            continue

        if in_notes:
            if not stripped:
                continue
            if is_subheading(line) or is_activity_heading(line) or is_image_note(line):
                in_notes = False
            else:
                note_lines.append(stripped)
                continue

        if not stripped:
            body.append("")
            continue

        body.append(stripped)

    return body, note_lines


def parse_notes(note_lines: list[str]) -> list[str]:
    if not note_lines:
        return []
    text = " ".join(note_lines)
    text = re.sub(r"\s+", " ", text)
    matches = list(re.finditer(r"([a-z])\s*(?:〔|选自)", text))
    if not matches:
        return [text]

    notes: list[str] = []
    for index, match in enumerate(matches):
        start = match.start()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        chunk = text[start:end].strip()
        notes.append(chunk)
    return notes


def format_paragraph_lines(lines: list[str]) -> list[str]:
    formatted: list[str] = []
    paragraph: list[str] = []
    list_item: str | None = None

    def flush_paragraph() -> None:
        if paragraph:
            formatted.append(normalize_space("".join(paragraph)))
            paragraph.clear()

    def flush_list_item() -> None:
        nonlocal list_item
        if list_item is not None:
            formatted.append(normalize_space(list_item))
            list_item = None

    for line in lines:
        text = line.strip()
        if not text:
            flush_list_item()
            flush_paragraph()
            if formatted and formatted[-1] != "":
                formatted.append("")
            continue

        if is_image_note(text):
            flush_list_item()
            flush_paragraph()
            formatted.append(text)
            formatted.append("")
            continue

        if is_subheading(text):
            flush_list_item()
            flush_paragraph()
            formatted.append(f"## {text}")
            formatted.append("")
            continue

        if is_activity_heading(text):
            flush_list_item()
            flush_paragraph()
            formatted.append(f"## {text}")
            formatted.append("")
            continue

        if is_numbered_item(text):
            flush_list_item()
            flush_paragraph()
            list_item = text
            continue

        if list_item is not None:
            list_item += text
            continue

        if is_author_line(text) and formatted and formatted[-1] == "":
            flush_list_item()
            formatted.append(f"**{text}**")
            formatted.append("")
            continue

        paragraph.append(text)

    flush_list_item()
    flush_paragraph()

    while formatted and formatted[-1] == "":
        formatted.pop()
    return formatted


def format_poem_lines(lines: list[str]) -> list[str]:
    formatted: list[str] = []
    stanza: list[str] = []
    paragraph: list[str] = []
    list_item: str | None = None

    def flush_stanza() -> None:
        if stanza:
            formatted.extend([f"> {row}" for row in stanza])
            formatted.append("")
            stanza.clear()

    def flush_paragraph() -> None:
        if paragraph:
            formatted.append(normalize_space("".join(paragraph)))
            formatted.append("")
            paragraph.clear()

    def flush_list_item() -> None:
        nonlocal list_item
        if list_item is not None:
            formatted.append(normalize_space(list_item))
            formatted.append("")
            list_item = None

    for line in lines:
        text = line.strip()
        if not text:
            flush_list_item()
            flush_stanza()
            flush_paragraph()
            continue

        if is_image_note(text):
            flush_list_item()
            flush_stanza()
            flush_paragraph()
            formatted.append(text)
            formatted.append("")
            continue

        if is_subheading(text):
            flush_list_item()
            flush_stanza()
            flush_paragraph()
            formatted.append(f"## {text}")
            formatted.append("")
            continue

        if is_activity_heading(text):
            flush_list_item()
            flush_stanza()
            flush_paragraph()
            formatted.append(f"## {text}")
            formatted.append("")
            continue

        if is_numbered_item(text):
            flush_list_item()
            flush_stanza()
            flush_paragraph()
            list_item = text
            continue

        if list_item is not None:
            list_item += text
            continue

        if is_author_line(text):
            flush_list_item()
            flush_stanza()
            flush_paragraph()
            formatted.append(f"**{text}**")
            formatted.append("")
            continue

        if paragraph:
            paragraph.append(text)
            continue

        if len(text) <= 22 or text.endswith(("，", "。", "？", "！", "；")):
            flush_paragraph()
            stanza.append(normalize_space(text))
        else:
            flush_stanza()
            paragraph.append(text)

    flush_list_item()
    flush_stanza()
    flush_paragraph()

    while formatted and formatted[-1] == "":
        formatted.pop()
    return formatted


def build_output(title: str, body_lines: list[str], note_lines: list[str], is_poem: bool) -> str:
    formatter = format_poem_lines if is_poem else format_paragraph_lines
    formatted_body = formatter(body_lines)
    notes = parse_notes(note_lines)

    output = [title, ""]
    output.extend(formatted_body)

    if notes:
        if output and output[-1] != "":
            output.append("")
        output.append("## 注释")
        output.append("")
        for note in notes:
            output.append(f"- {note}")

    while output and output[-1] == "":
        output.pop()
    return "\n".join(output) + "\n"


def format_file(path: Path, destination: Path) -> None:
    lines = path.read_text(encoding="utf-8").splitlines()
    title = lines[0].strip()
    body_lines, note_lines = split_body_and_notes(lines[1:])
    content = build_output(title, body_lines, note_lines, path.name in POEM_FILES)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(content, encoding="utf-8")


def main() -> None:
    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for path in sorted(SOURCE_DIR.rglob("*.md")):
        relative = path.relative_to(SOURCE_DIR)
        format_file(path, OUTPUT_DIR / relative)


if __name__ == "__main__":
    main()
