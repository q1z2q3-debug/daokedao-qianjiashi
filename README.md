# 润泽说 道可道之千家诗

蒙学诗课：一课一诗，四句原文带拼音，逐句一解；儿童版认三个字，书法栏两字田字格，主图一诗一张（Pillow 分层代码作画，按节令与地点，不混物候）。

- 读本：https://q1z2q3-debug.github.io/daokedao-qianjiashi/
- 目录：https://q1z2q3-debug.github.io/daokedao-qianjiashi/mulu.html

## 体例

每课一页，六层：

1. **原文**：四句大字，每字上方一行拼音（多音字按本诗读法人工校正，`scripts/qjs_pinyin.py`）；
2. **逐句一解**：句加粗，释文随段，一句一段，不用表；
3. **儿童版**：这一课在说什么／今天做三件／认三个字；
4. **书法栏**：两字田字格，页内内联矢量，字形取内嵌楷体子集；
5. **主图**：1328×1776 竖幅，`scripts/scene_qjs.py`；
6. **跟读音轨**：`docs/audio/lessonNNN.mp3`，有则 base64 内嵌（暂未录）。

## 卷次

| 卷 | 课 | 状态 |
|---|---|---|
| 卷一 七绝（一） | 001–006 | 已刊（春日偶成、春日、春宵、城东早春、春夜、初春小雨） |
| 卷一 七绝（二） | 007–012 | 已刊（元日、上元侍宴、立春偶成、打球图、宫词、廷试） |
| 卷一 七绝（三） | 013–018 | 已刊（咏华清宫、清平调词、题邸间壁、绝句、海棠、清明） |

## 构建

```bash
python3 scripts/scene_qjs.py      # 主图
python3 scripts/qjs_build.py       # 课页／卷首／目录
python3 scripts/embed_fonts.py     # 楷体与拼音子集内嵌
```

## 出处与许可

- 诗作取自通行本《千家诗》（旧题王相注本），诗文为公版；
- 楷体 AR PL UKai CN（Arphic Public License），拼音 SIL Andika（OFL），子集随附许可；
- 本工程文字、图版、体例：© 润泽（乔忠），CC BY-NC-SA 4.0。
