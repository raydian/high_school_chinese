from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import shutil


ROOT = Path("/Users/yxy/document/jay/high_school_chinese")
SOURCE_MD = ROOT / "output/markdown/普通高中教科书·语文必修 上册.md"
OUTPUT_DIR = ROOT / "output/按单元拆分"


@dataclass(frozen=True)
class Section:
    unit: str
    title: str
    anchor: str
    filename: str
    heading: str


SECTIONS = [
    Section("第一单元", "单元导读", "         第一单元", "第一单元-单元导读.md", "第一单元 单元导读"),
    Section("第一单元", "沁园春·长沙", "## 第 9 页", "第一单元-第1课-沁园春·长沙.md", "第一单元 第1课 沁园春·长沙"),
    Section("第一单元", "立在地球边上放号", "## 第 11 页", "第一单元-第2课-立在地球边上放号.md", "第一单元 第2课 立在地球边上放号"),
    Section("第一单元", "红烛", "                                 红   烛", "第一单元-第2课-红烛.md", "第一单元 第2课 红烛"),
    Section("第一单元", "峨日朵雪峰之侧", "                            峨日朵雪峰之侧", "第一单元-第2课-峨日朵雪峰之侧.md", "第一单元 第2课 峨日朵雪峰之侧"),
    Section("第一单元", "致云雀", "                                  致云雀", "第一单元-第2课-致云雀.md", "第一单元 第2课 致云雀"),
    Section("第一单元", "百合花", "## 第 19 页", "第一单元-第3课-百合花.md", "第一单元 第3课 百合花"),
    Section("第一单元", "哦，香雪", "## 第 26 页", "第一单元-第3课-哦，香雪.md", "第一单元 第3课 哦，香雪"),
    Section("第一单元", "单元学习任务", "              单元学习任务", "第一单元-单元学习任务.md", "第一单元 单元学习任务"),
    Section("第二单元", "单元导读", "         第二单元", "第二单元-单元导读.md", "第二单元 单元导读"),
    Section("第二单元", "喜看稻菽千重浪", "## 第 39 页", "第二单元-第4课-喜看稻菽千重浪.md", "第二单元 第4课 喜看稻菽千重浪"),
    Section("第二单元", "心有一团火，温暖众人心", "## 第 45 页", "第二单元-第4课-心有一团火，温暖众人心.md", "第二单元 第4课 心有一团火，温暖众人心"),
    Section("第二单元", "“探界者”钟扬", "## 第 50 页", "第二单元-第4课-“探界者”钟扬.md", "第二单元 第4课 “探界者”钟扬"),
    Section("第二单元", "以工匠精神雕琢时代品质", "## 第 58 页", "第二单元-第5课-以工匠精神雕琢时代品质.md", "第二单元 第5课 以工匠精神雕琢时代品质"),
    Section("第二单元", "芣苢", "## 第 60 页", "第二单元-第6课-芣苢.md", "第二单元 第6课 芣苢"),
    Section("第二单元", "插秧歌", "                           插秧歌", "第二单元-第6课-插秧歌.md", "第二单元 第6课 插秧歌"),
    Section("第二单元", "单元学习任务", "              单元学习任务", "第二单元-单元学习任务.md", "第二单元 单元学习任务"),
    Section("第三单元", "单元导读", "         第三单元", "第三单元-单元导读.md", "第三单元 单元导读"),
    Section("第三单元", "短歌行", "## 第 65 页", "第三单元-第7课-短歌行.md", "第三单元 第7课 短歌行"),
    Section("第三单元", "归园田居（其一）", "## 第 66 页", "第三单元-第7课-归园田居（其一）.md", "第三单元 第7课 归园田居（其一）"),
    Section("第三单元", "梦游天姥吟留别", "## 第 67 页", "第三单元-第8课-梦游天姥吟留别.md", "第三单元 第8课 梦游天姥吟留别"),
    Section("第三单元", "登高", "## 第 68 页", "第三单元-第8课-登高.md", "第三单元 第8课 登高"),
    Section("第三单元", "琵琶行并序", "## 第 69 页", "第三单元-第8课-琵琶行并序.md", "第三单元 第8课 琵琶行并序"),
    Section("第三单元", "念奴娇·赤壁怀古", "## 第 72 页", "第三单元-第9课-念奴娇·赤壁怀古.md", "第三单元 第9课 念奴娇·赤壁怀古"),
    Section("第三单元", "永遇乐·京口北固亭怀古", "## 第 73 页", "第三单元-第9课-永遇乐·京口北固亭怀古.md", "第三单元 第9课 永遇乐·京口北固亭怀古"),
    Section("第三单元", "声声慢（寻寻觅觅）", "## 第 74 页", "第三单元-第9课-声声慢（寻寻觅觅）.md", "第三单元 第9课 声声慢（寻寻觅觅）"),
    Section("第三单元", "单元学习任务", "              单元学习任务", "第三单元-单元学习任务.md", "第三单元 单元学习任务"),
    Section("第四单元", "单元导读", "         第四单元", "第四单元-单元导读.md", "第四单元 单元导读"),
    Section("第四单元", "学习活动一 记录家乡的人和物", "         一  记录家乡的人和物", "第四单元-学习活动一-记录家乡的人和物.md", "第四单元 学习活动一 记录家乡的人和物"),
    Section("第四单元", "学习活动二 家乡文化生活现状调查", "         二  家乡文化生活现状调查", "第四单元-学习活动二-家乡文化生活现状调查.md", "第四单元 学习活动二 家乡文化生活现状调查"),
    Section("第四单元", "学习活动三 参与家乡文化建设", "         三  参与家乡文化建设", "第四单元-学习活动三-参与家乡文化建设.md", "第四单元 学习活动三 参与家乡文化建设"),
    Section("第五单元", "单元导读", "         第五单元", "第五单元-单元导读.md", "第五单元 单元导读"),
    Section("第五单元", "《乡土中国》", "## 第 87 页", "第五单元-整本书阅读-乡土中国.md", "第五单元 整本书阅读 《乡土中国》"),
    Section("第六单元", "单元导读", "         第六单元", "第六单元-单元导读.md", "第六单元 单元导读"),
    Section("第六单元", "劝学", "## 第 91 页", "第六单元-第10课-劝学.md", "第六单元 第10课 劝学"),
    Section("第六单元", "师说", "## 第 92 页", "第六单元-第10课-师说.md", "第六单元 第10课 师说"),
    Section("第六单元", "反对党八股（节选）", "## 第 95 页", "第六单元-第11课-反对党八股（节选）.md", "第六单元 第11课 反对党八股（节选）"),
    Section("第六单元", "拿来主义", "## 第 101 页", "第六单元-第12课-拿来主义.md", "第六单元 第12课 拿来主义"),
    Section("第六单元", "读书：目的和前提", "## 第 104 页", "第六单元-第13课-读书：目的和前提.md", "第六单元 第13课 读书：目的和前提"),
    Section("第六单元", "上图书馆", "## 第 107 页", "第六单元-第13课-上图书馆.md", "第六单元 第13课 上图书馆"),
    Section("第六单元", "单元学习任务", "              单元学习任务", "第六单元-单元学习任务.md", "第六单元 单元学习任务"),
    Section("第七单元", "单元导读", "         第七单元", "第七单元-单元导读.md", "第七单元 单元导读"),
    Section("第七单元", "故都的秋", "## 第 113 页", "第七单元-第14课-故都的秋.md", "第七单元 第14课 故都的秋"),
    Section("第七单元", "荷塘月色", "## 第 116 页", "第七单元-第14课-荷塘月色.md", "第七单元 第14课 荷塘月色"),
    Section("第七单元", "我与地坛（节选）", "## 第 119 页", "第七单元-第15课-我与地坛（节选）.md", "第七单元 第15课 我与地坛（节选）"),
    Section("第七单元", "赤壁赋", "## 第 125 页", "第七单元-第16课-赤壁赋.md", "第七单元 第16课 赤壁赋"),
    Section("第七单元", "登泰山记", "## 第 127 页", "第七单元-第16课-登泰山记.md", "第七单元 第16课 登泰山记"),
    Section("第七单元", "单元学习任务", "              单元学习任务", "第七单元-单元学习任务.md", "第七单元 单元学习任务"),
    Section("第八单元", "单元导读", "         第八单元", "第八单元-单元导读.md", "第八单元 单元导读"),
    Section("第八单元", "学习活动一 丰富词语积累", "         一  丰富词语积累", "第八单元-学习活动一-丰富词语积累.md", "第八单元 学习活动一 丰富词语积累"),
    Section("第八单元", "学习活动二 把握古今词义的联系与区别", "         二  把握古今词义的联系与区别", "第八单元-学习活动二-把握古今词义的联系与区别.md", "第八单元 学习活动二 把握古今词义的联系与区别"),
    Section("第八单元", "学习活动三 词义的辨析和词语的使用", "         三  词义的辨析和词语的使用", "第八单元-学习活动三-词义的辨析和词语的使用.md", "第八单元 学习活动三 词义的辨析和词语的使用"),
    Section("第八单元", "古诗词诵读导读", "             古诗词诵读", "第八单元-古诗词诵读-导读.md", "第八单元 古诗词诵读 导读"),
    Section("第八单元", "静女", "                             静女其姝 ，俟 我于城隅 。", "第八单元-古诗词诵读-静女.md", "第八单元 古诗词诵读 静女"),
    Section("第八单元", "涉江采芙蓉", "                                 涉江采芙蓉", "第八单元-古诗词诵读-涉江采芙蓉.md", "第八单元 古诗词诵读 涉江采芙蓉"),
    Section("第八单元", "虞美人（春花秋月何时了）", "                                  虞美人", "第八单元-古诗词诵读-虞美人（春花秋月何时了）.md", "第八单元 古诗词诵读 虞美人（春花秋月何时了）"),
    Section("第八单元", "鹊桥仙（纤云弄巧）", "                                   鹊桥仙", "第八单元-古诗词诵读-鹊桥仙（纤云弄巧）.md", "第八单元 古诗词诵读 鹊桥仙（纤云弄巧）"),
]


def clean_body(text: str) -> str:
    lines = text.splitlines()
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return "\n".join(lines).rstrip() + "\n"


def section_text(lines: list[str], start: int, end: int) -> str:
    body = "\n".join(lines[start:end])
    return clean_body(body)


def normalize(text: str) -> str:
    return "".join(text.split())


def find_anchor(lines: list[str], anchor: str, start: int) -> int:
    normalized_anchor = normalize(anchor)
    for index in range(start, len(lines)):
        if normalize(lines[index]) == normalized_anchor:
            return index
    for index in range(start, len(lines)):
        normalized_line = normalize(lines[index])
        if normalized_anchor in normalized_line:
            return index
    raise ValueError(f"Anchor not found after line {start + 1}: {anchor!r}")


def write_section(section: Section, body: str) -> None:
    unit_dir = OUTPUT_DIR / section.unit
    unit_dir.mkdir(parents=True, exist_ok=True)
    output_path = unit_dir / section.filename
    content = f"# {section.heading}\n\n{body}"
    output_path.write_text(content, encoding="utf-8")


def main() -> None:
    lines = SOURCE_MD.read_text(encoding="utf-8").splitlines()

    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    body_start = find_anchor(lines, "## 第 8 页", 0)
    starts: list[int] = []
    search_from = body_start
    for section in SECTIONS:
        start = find_anchor(lines, section.anchor, search_from)
        starts.append(start)
        search_from = start + 1

    ends = starts[1:] + [len(lines)]
    for section, start, end in zip(SECTIONS, starts, ends):
        body = section_text(lines, start, end)
        write_section(section, body)

    index_lines = ["# 普通高中教科书·语文必修 上册 按单元拆分", ""]
    units = []
    for section in SECTIONS:
        if section.unit not in units:
            units.append(section.unit)

    for unit in units:
        index_lines.append(f"## {unit}")
        index_lines.append("")
        for section in [item for item in SECTIONS if item.unit == unit]:
            rel = f"{unit}/{section.filename}"
            index_lines.append(f"- [{section.heading}]({rel})")
        index_lines.append("")

    (OUTPUT_DIR / "目录.md").write_text("\n".join(index_lines), encoding="utf-8")


if __name__ == "__main__":
    main()
