"""千家诗课页拼音：pypinyin 生成，多音字按本诗读法人工校正。

用法：py_line("云淡风轻近午天，") -> ["yún","dàn",...]（不含标点）。
校正表以「句 + 字位」为准，避免一串全局替换误伤他课。
"""
from pypinyin import pinyin, Style

# (句, 字序从 0 起) -> 本读
CORR = {
    ("草色遥看近却无，", 5): "kān",     # 看花人、遥看：平声 kān
    ("出门俱是看花人。", 5): "kān",
    ("绝胜烟柳满皇都。", 6): "dū",      # 皇都：京城 dū
    ("胜日寻芳泗水滨，", 0): "shèng",
    ("春宵一刻值千金，", 2): "yí",      # 一 在去声前变阳平
    ("无边光景一时新。", 5): "yì",      # 一 在阳平前变去声
    ("最是一年春好处，", 4): "yì",
    ("爆竹声中一岁除，", 4): "yí",      # 一 在去声前
    ("一朵红云捧玉皇。", 0): "yì",      # 一 在三声前
    ("侍臣鹄立通明殿，", 2): "hú",      # 鹄立：如天鹅而立
    ("无复明朝谏疏来。", 3): "zhāo",    # 明朝＝明天早上
    ("都入长杨作雨声。", 3): "cháng",   # 长杨：高大的杨树
    ("云想衣裳花想容，", 3): "cháng",   # 衣裳：衣与裳
    ("春风拂槛露华浓。", 4): "jiàn",    # 槛：栏杆 jiàn
    ("翠掩重门燕子闲。", 2): "chóng",   # 重门：一重一重
    ("一行白鹭上青天。", 0): "yì",      # 一 在阳平前变去声
    ("门泊东吴万里船。", 3): "bó",      # 泊：船靠岸
    ("家家扶得醉人归。", 3): "de",      # 扶得：结构助词，轻声
    ("春城无处不飞花，", 3): "chù",      # 无处不：没有一处
    ("寒食东风御柳斜。", 6): "xiá",      # 斜：叶韵读 xiá
    ("天上碧桃和露种，", 6): "zhòng",    # 种：种植
    ("玉碗盛来琥珀光。", 2): "chéng",    # 盛：盛起来
    ("玄都观里桃千树，", 3): "guàn",    # 观：道观
    ("种桃道士归何处，", 0): "zhòng",    # 种：种植
    ("糁径杨花铺白毡，", 4): "pū",        # 铺：平铺



}

PUNCT = "，。！？；：、"


def py_line(line):
    items = pinyin(line, style=Style.TONE, errors="ignore")
    chars = [c for c in line if c not in PUNCT]
    out = []
    for i, c in enumerate(chars):
        v = CORR.get((line, i))
        out.append(v if v else (items[i][0] if i < len(items) else ""))
    return chars, out


def py_word(w):
    items = pinyin(w, style=Style.TONE, errors="ignore")
    return items[0][0] if items else ""


if __name__ == "__main__":
    for l in ["草色遥看近却无。", "绝胜烟柳满皇都。"]:
        print(py_line(l))
