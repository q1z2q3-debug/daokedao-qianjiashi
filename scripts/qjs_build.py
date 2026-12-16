#!/usr/bin/env python3
"""《润泽说 道可道之千家诗》课页／卷首／目录装配器。

- 一课一诗，一手数据在 scripts/data_qjs_*.py
- 原文每字带拼音（qjs_pinyin 生成，多音字人工校正）
- 注释逐句一解（句加粗、释文随段，不用表）
- 书法栏两字田字格，字形取页面内嵌 RunzeKai
- 主图 docs/img/lessonNNN.png（scene_qjs.py 用 Pillow 画）
- 跟读音轨 docs/audio/lessonNNN.mp3，有则 base64 内嵌
"""
import base64, glob, importlib.util, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.join(ROOT, "docs")
BOOK = "润泽说 道可道之千家诗"
sys.path.insert(0, HERE)
from qjs_pinyin import py_line, py_word  # noqa: E402

CN = "〇一二三四五六七八九"
VERSION = open(os.path.join(ROOT, "VERSION")).read().strip() or "0.1.0"


def cn_num(n):
    if not n:
        return "〇"
    if n < 100:
        if n <= 10:
            return "一二三四五六七八九十"[n - 1]
        if n < 20:
            return "十" + (CN[n % 10] if n % 10 else "")
        return CN[n // 10] + "十" + (CN[n % 10] if n % 10 else "")
    # 100 以上：一课一号，续卷一 097 起也走这里
    s = CN[n // 100] + "百"
    r = n % 100
    if not r:
        return s
    if r < 10:
        return s + "零" + CN[r]
    if r < 20:
        return s + "一十" + (CN[r % 10] if r % 10 else "")
    return s + CN[r // 10] + "十" + (CN[r % 10] if r % 10 else "")


def load():
    out = []
    for f in sorted(glob.glob(os.path.join(HERE, "data_qjs_*.py"))):
        name = os.path.basename(f)[:-3]
        spec = importlib.util.spec_from_file_location(name, f)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        out += m.LESSONS
    return sorted(out, key=lambda d: d["no"])


CSS = """
<style>
.booktitle{letter-spacing:.2em}
:root{--ink:#3A342C;--ink2:#5d544a;--mute:#8b8377;--red:#9b2d20;--line:#e0d6c4;--paper:#fffdf7}
.verse{margin:20px 0 6px;padding:18px 6px 10px;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.verse .ln{display:flex;flex-wrap:wrap;justify-content:center;margin:2px 0;line-height:1}
.ch{display:inline-block;text-align:center;margin:6px 7px 12px;min-width:1.15em}
.ch i{display:block;font-style:normal;font-family:"RunzePinyin","Andika",Georgia,serif;font-size:13px;color:#6b4b30;letter-spacing:.01em;line-height:1.5}
.ch b{display:block;font-weight:400;font-family:"RunzeKai",KaiTi,"Kaiti SC",serif;font-size:42px;color:#26221d;line-height:1.12}
.pu{display:inline-block;font-family:"RunzeKai",serif;font-size:32px;color:#8b8377;margin:0 1px;vertical-align:bottom}
.pu i{display:block;font-size:13px;line-height:1.5;color:transparent}
@media(max-width:520px){.ch b{font-size:33px}.ch i{font-size:11.5px}.ch{margin:4px 5px 9px}.pu{font-size:25px}}
.notes{list-style:none;padding:0;margin:16px 0 0}
.notes li{margin:0 0 15px;padding-left:14px;border-left:2px solid #e7ddcd}
.notes li b{font-family:"RunzeKai",serif;font-size:21px;color:#a6362c;letter-spacing:.03em}
.notes li p{margin:6px 0 0;font-size:15px;line-height:2;color:var(--ink)}
.kao{margin:14px 0 0;padding:14px 16px;border-left:2px solid #c9b79a;background:#fbf7ef;font-size:14px;line-height:2;color:#5d544a}
.kao p{margin:0 0 8px}
.kao p:last-child{margin:0}
.kid{margin:18px 0 0}
.kid h2{font-size:16px;letter-spacing:.1em;margin:18px 0 6px;color:#3b352d}
.kid p{font-size:15px;line-height:1.95;color:var(--ink)}
.kid ol{margin:4px 0 0 1.2em;padding:0}
.kid ol li{margin:4px 0;font-size:15px;line-height:1.9;color:var(--ink2)}
.kid ol.zi li b{font-family:"RunzeKai",serif;font-size:20px;color:#a6362c;margin-right:8px}
.shufa-svg{width:100%;height:auto;border:1px solid #e3ddd0;border-radius:4px;display:block;background:#f4ecda;margin-top:8px}
.hero{width:100%;height:auto;display:block;border:1px solid #e3ddd0;border-radius:4px;margin:16px 0 4px}
.figcap{font-size:12.5px;color:var(--mute);margin:0 0 4px}
.audio{margin:16px 0 6px;padding:12px 14px;border:1px solid #e3ddd0;background:#fffdf7;border-radius:4px}
.audio h3{margin:0 0 2px;font-size:17px;letter-spacing:.08em;color:#3b352d}
.audio p{margin:2px 0 8px;font-size:12.5px;color:var(--mute)}
.audio audio{width:100%;height:38px}
h2.sect{font-size:17px;letter-spacing:.14em;margin:26px 0 4px;padding-top:14px;border-top:1px solid var(--line);color:#3b352d}
table.mtab{width:100%;border-collapse:collapse;font-size:14px;margin:8px 0 10px}
table.mtab th{font-weight:400;color:var(--mute);text-align:left;padding:8px 6px;border-bottom:1px solid #d9cdb8;white-space:nowrap;font-size:12.5px;letter-spacing:.08em}
table.mtab td{padding:10px 6px;border-bottom:1px solid #ece3d4;vertical-align:top}
table.mtab td.c-no{color:var(--mute);font-variant-numeric:tabular-nums;white-space:nowrap}
table.mtab td.c-title{width:38%}
table.mtab td.c-title a{color:var(--ink);text-decoration:none}
table.mtab td.c-title a:hover{color:var(--red)}
table.mtab td.c-sec{white-space:nowrap;color:var(--mute);font-size:12.5px}
table.mtab td.c-sur{color:var(--ink2);font-size:13px}
@media(max-width:560px){
 table.mtab{display:block;font-size:13px}
 table.mtab thead{display:none}
 table.mtab tbody,table.mtab tr{display:block;width:100%}
 table.mtab tr{padding:10px 0 9px;border-bottom:1px solid #ece3d4}
 table.mtab td{display:block;width:auto;border:0;padding:0 0 3px}
 table.mtab td.c-no{font-size:11px}
 table.mtab td.c-title{font-size:15.5px;line-height:1.5}
 table.mtab td.c-sec{font-size:11.5px}
 table.mtab td.c-sur{font-size:12.5px;color:#6f6658}
}
.qbar{position:sticky;top:0;z-index:9;margin:20px 0 14px;padding:12px 0 10px;background:#F7F4EE;box-shadow:0 12px 12px -12px rgba(58,52,44,.28)}
.qin{width:100%;box-sizing:border-box;padding:11px 13px;font:15px/1.4 system-ui,-apple-system,"PingFang SC",sans-serif;color:var(--ink);background:#fffdf7;border:1px solid #d9cdb8;border-radius:3px;outline:none}
.qin:focus{border-color:var(--red)}
.qchips{display:flex;flex-wrap:wrap;gap:7px;margin:9px 0 0}
.qchip{padding:5px 11px;font:13px/1.5 system-ui,-apple-system,"PingFang SC",sans-serif;color:#6b6355;background:#fffdf7;border:1px solid #ddd2bf;border-radius:14px;cursor:pointer;text-decoration:none}
.qchip.on{color:#fff;background:var(--red);border-color:var(--red)}
.qlink{color:var(--red);border-style:dashed}
.qstat{display:flex;justify-content:space-between;margin:9px 2px 0;font:12.5px/1.6 system-ui,sans-serif;color:var(--mute)}
.qclear{color:var(--red);cursor:pointer}
.empty{display:none;margin:18px 0;padding:14px;border:1px dashed #ddd2bf;border-radius:3px;font-size:13.5px;color:var(--mute);text-align:center}
mark{background:#f6e3a1;color:inherit;padding:0 1px;border-radius:2px}
.apk{margin:22px 0 6px;padding:16px 18px;border:1px solid #e0d6c4;background:#fffdf7;border-radius:4px}
.apk h2{margin:0 0 6px;font-size:19px;letter-spacing:.1em}
.apk p{margin:0 0 10px;font-size:14px;color:#5d544a;line-height:1.9}
.apkbtn{display:inline-block;padding:9px 16px;border:1px solid var(--red);border-radius:3px;color:var(--red);font-size:14px;letter-spacing:.06em}
</style>
"""


def verse_html(lines):
    out = []
    for line in lines:
        chars, py = py_line(line)
        cells = []
        for c, p in zip(chars, py):
            cells.append(f'<span class="ch"><i>{p}</i><b>{c}</b></span>')
        for pu in re.findall("[，。]", line):
            cells.append(f'<span class="pu"><i>·</i>{pu}</span>')
        out.append('<div class="ln">' + "".join(cells) + "</div>")
    return "\n".join(out)


def shufa_svg(d):
    chars = d["shufa"]
    cell, gap, pad, head = 300, 26, 20, 34
    w = len(chars) * cell + (len(chars) - 1) * gap + pad * 2
    h = cell + head + 20
    parts = [f'<svg class="shufa-svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="第{d["no"]:03d}课 书写格">',
             f'<rect width="{w}" height="{h}" fill="#f4ecda"/>',
             f'<text x="{pad}" y="26" font-family="RunzeKai" font-size="16" fill="#8b7d68">{d["title"]}</text>']
    for i, (hz, py) in enumerate(chars):
        x = pad + i * (cell + gap)
        y = head + 4
        parts += [f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="#faf4e4" stroke="#cbbca1" stroke-width="1.4"/>',
                  f'<line x1="{x+cell/2}" y1="{y}" x2="{x+cell/2}" y2="{y+cell}" stroke="#dccfb2" stroke-width="1" stroke-dasharray="9 7"/>',
                  f'<line x1="{x}" y1="{y+cell/2}" x2="{x+cell}" y2="{y+cell/2}" stroke="#dccfb2" stroke-width="1" stroke-dasharray="9 7"/>',
                  f'<text x="{x+cell/2}" y="{y+cell*0.5+62}" text-anchor="middle" font-family="RunzeKai" font-size="150" fill="#241f1b">{hz}</text>',
                  f'<text x="{x+8}" y="{y+cell-12}" font-family="RunzePinyin" font-size="16" fill="#8b7d68">{py}</text>']
    parts.append("</svg>")
    return "\n".join(parts)


def audio_block(no):
    p = os.path.join(DOCS, "audio", "lesson%03d.mp3" % no)
    if not os.path.exists(p):
        return ""
    b64 = base64.b64encode(open(p, "rb").read()).decode()
    kb = os.path.getsize(p) // 1024
    return f"""<div class="audio">
<h3>跟读 · 本课</h3>
<p>报题后四句慢读一遍（{kb} KB，内嵌，离线可播）</p>
<audio controls preload="metadata" src="data:audio/mpeg;base64,{b64}"></audio>
</div>
"""


def img_block(d):
    p = os.path.join(DOCS, "img", "lesson%03d.png" % d["no"])
    if not os.path.exists(p):
        return ""
    return (f'<img class="hero" src="img/lesson{d["no"]:03d}.png" alt="第{d["no"]:03d}课 {d["title"]} 主图" loading="lazy">\n'
            f'<div class="figcap">图 · {d["title"]}（{d["note"]}）</div>')


def kao_block(d):
    k = d.get("kao")
    if not k:
        return ""
    body = "".join(f"<p>{x}</p>" for x in (k if isinstance(k, list) else [k]))
    return f'<h2 class="sect">备考</h2>\n<div class="kao">{body}</div>\n'


def lesson_html(d):
    notes = "\n".join(f"<li><b>{s}</b><p>{t}</p></li>" for s, t in d["notes"])
    do = "\n".join(f"<li>{x}</li>" for x in d["kid"]["do"])
    zi = "\n".join(f'<li><b>{z}</b>{p}　{t}</li>' for z, p, t in d["kid"]["zi"])
    return f"""<!doctype html>
<html lang="zh-Hans"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>第{d["no"]:03d}课 {d["title"]} · {BOOK}</title>
<meta name="description" content="{d["title"]}（{d["dyn"]}·{d["author"]}）：四句原文带拼音，逐句一解，儿童版认三个字，书法栏可打印临写。">
<link rel="stylesheet" href="base.css"><link rel="stylesheet" href="theme.css">
{CSS}</head>
<body><div class="page">

<div class="top"><span class="booktitle">{BOOK}</span><span>第{cn_num(d["no"])}课</span></div>
<h1>{d["title"]}</h1>
<div class="byline">〔{d["dyn"]}〕{d["author"]}　·　{d["note"]}</div>

<div class="verse">
{verse_html(d["lines"])}
</div>

{audio_block(d["no"])}

<h2 class="sect">逐句一解</h2>
<ul class="notes">
{notes}
</ul>
{kao_block(d)}

<div class="kid">
<h2>这一课在说什么</h2>
<p>{d["kid"]["say"]}</p>
<h2>今天做三件</h2>
<ol>{do}</ol>
<h2>认三个字</h2>
<ol class="zi">{zi}</ol>
</div>

<h2 class="sect">书法 · 两字临写</h2>
{shufa_svg(d)}

<h2 class="sect">主图</h2>
{img_block(d)}

<footer><span>{BOOK}</span><span>第{d["no"]:03d}课　<a href="mulu.html" style="color:#9b2d20">目录</a> <a href="index.html" style="color:#9b2d20">卷首</a></span></footer>
</div></body></html>
"""


def apk_block():
    d = os.path.join(DOCS, "dl")
    cands = sorted(glob.glob(os.path.join(d, "daokedao-qianjiashi-v*.apk")))
    if not cands:
        return ""
    name = os.path.basename(cands[-1])
    ver = name.split("-v")[-1][:-4]
    mb = os.path.getsize(cands[-1]) / 1024 / 1024
    return f"""<!-- apk-dl:start -->
<div class="apk"><h2>安卓离线包</h2>
<p>全站离线可读，含已刊课页、主图与跟读音轨，不联网也能读。</p>
<p><a class="apkbtn" href="dl/{name}">下载 APK · {mb:.0f} MB · v{ver}</a></p></div>
<!-- apk-dl:end -->
"""


MULU_JS = r"""
(function(){
  var q=document.getElementById('q'), cnt=document.getElementById('cnt'),
      clear=document.getElementById('qclear'), empty=document.getElementById('empty'),
      tb=document.getElementById('mtb');
  var rows=[].slice.call(tb.querySelectorAll('tr'));
  rows.forEach(function(tr){ tr._t=tr.querySelector('.c-title'); tr._txt=tr.getAttribute('data-t'); });
  var kind='', sec='';
  function norm(s){ return (s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/\s+/g,' ').trim(); }
  function esc(s){ var m={'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}; return s.replace(/[&<>"']/g,function(c){return m[c];}); }
  function hl(cell, text, toks){
    if(!toks.length){ cell.innerHTML=esc(text); return; }
    var k=[]; toks.forEach(function(t){ k.push(t.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')); });
    var re=new RegExp('('+k.join('|')+')','ig');
    cell.innerHTML=esc(text).replace(re,'<mark>$1</mark>');
  }
  function apply(){
    var raw=q.value.trim(), v=norm(raw);
    var num=null, m=raw.match(/(\d{1,3})/); if(m) num=parseInt(m[1],10);
    var toks=v?v.split(' ').filter(Boolean):[];
    var hit=0;
    rows.forEach(function(tr){
      var no=parseInt(tr.getAttribute('data-no'),10);
      var ok=(!kind||tr.getAttribute('data-kind')===kind)&&(!sec||tr.getAttribute('data-sec').indexOf(sec)===0);
      if(ok&&toks.length){
        var hay=[tr.getAttribute('data-py'),norm(tr.getAttribute('data-ac')),
                 norm(tr.getAttribute('data-sec')),norm(tr.getAttribute('data-poem')),norm(tr._txt)].join(' ');
        ok=toks.every(function(t){
          var digits=t.replace(/[^0-9]/g,'');
          if(/^第?\d+课?$/.test(t)) return digits?no===parseInt(digits,10):true;
          return hay.indexOf(t)>=0;
        });
      }
      tr.style.display=ok?'':'none';
      if(ok) hit++;
      hl(tr._t, tr._txt, ok?toks.filter(function(t){return /[^\d第课]/.test(t);}):[]);
    });
    cnt.textContent='命中 '+hit+' 课';
    empty.style.display=hit?'none':'block';
  }
  q.addEventListener('input',apply);
  clear.addEventListener('click',function(){
    q.value=''; kind=''; sec='';
    [].forEach.call(document.querySelectorAll('.qchip'),function(b){ b.classList.remove('on'); });
    var all=document.querySelector('.qchip[data-kind=""]'); if(all) all.classList.add('on');
    apply(); q.focus();
  });
  [].forEach.call(document.querySelectorAll('.qchip'),function(b){
    b.addEventListener('click',function(){
      if(b.dataset.sec){
        var s=b.dataset.sec; sec=(sec===s)?'':s;
        [].forEach.call(document.querySelectorAll('.qchip[data-sec]'),function(x){ x.classList.toggle('on', x.dataset.sec===sec); });
      } else if(b.dataset.kind!==undefined){
        var k2=b.dataset.kind; kind=(kind===k2)?'':k2;
        [].forEach.call(document.querySelectorAll('.qchip[data-kind]'),function(x){ x.classList.toggle('on', x.dataset.kind===kind); });
      }
      apply();
    });
  });
  q.addEventListener('keydown',function(e){
    if(e.key!=='Enter') return;
    var vis=rows.filter(function(tr){return tr.style.display!=='none';});
    if(vis.length===1){ location.href=vis[0].querySelector('.c-title a').getAttribute('href'); }
  });
  apply();
})();
"""


def index_html(lessons):
    cards = "\n".join(
        f'<a class="card" href="lesson{d["no"]:03d}.html"><span class="n">{d["no"]:03d}</span>'
        f'<span class="t">{d["title"]}</span><span class="d">〔{d["dyn"]}〕{d["author"]}</span></a>'
        for d in lessons)
    vols = {}
    for d in lessons:
        vols.setdefault(d["sec"].split("（")[0].strip(), []).append(d)
    secblocks = "\n".join(
        f'<div class="sec"><h2>{k}（<span class="cnt">{len(v)}</span> 课）</h2><div class="lessons">{chr(10).join(f"""<a class="card" href="lesson{dd["no"]:03d}.html"><span class="n">{dd["no"]:03d}</span><span class="t">{dd["title"]}</span><span class="d">〔{dd["dyn"]}〕{dd["author"]}</span></a>""" for dd in v)}</div></div>'
        for k, v in vols.items())
    return f"""<!doctype html>
<html lang="zh-Hans"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{BOOK} · 蒙学读本</title>
<meta name="description" content="千家诗一课一诗：原文带拼音，逐句一解，儿童版认字，书法栏临写，主图一诗一张。">
<link rel="stylesheet" href="base.css"><link rel="stylesheet" href="theme.css">{CSS}</head>
<body><div class="page">
<div class="top"><span class="booktitle">{BOOK}</span><span>已刊 {len(lessons)} 课</span></div>
<h1>千 家 诗</h1>
<div class="byline">润 泽 说 · 道 可 道 · 蒙 学 读 本</div>

<div class="lead">
<p>《千家诗》是旧时蒙学的诗课。它不是一部选得最全的诗集，而是一部<strong>按四季与场合排好、拿来开口读</strong>的诗集：春日、春宵、早春、春夜，一年顺着读下来，孩子先记住的是节令，不是诗话。</p>
<p>这一本一课一诗，四句大字带拼音，逐句一解——先讲这一句在写什么，再讲它凭什么这样写；儿童版只留「这一课在说什么、今天做三件、认三个字」；书法栏两字田字格可打印临写；主图一诗一张，按节令与地点画，不乱入物候。</p>
</div>

{apk_block()}

<div class="meta chips"><span class="chip-label">已刊</span><span class="chip on">{len(lessons)} 课</span></div>
{secblocks}
<div class="kai">
<h2 class="sect">校订与异文说明</h2>
<div class="kao"><p>《花影》旧本《千家诗》署苏轼，本卷仍署苏轼；《宋诗钞》系之谢枋得，一说并存，见 031 课备考。</p><p>《游园不值》旧本作「十扣柴扉九不开」，本卷守旧本；通行本（《宋诗钞》）作「小扣柴扉久不开」，异文见 023 课备考，正文与音轨不改。</p><p>041–042 次序依《千家诗》旧本次第（蚕妇吟、寒夜）；中华书局张立敏本次序为暮春即事—登山—蚕妇吟—晚春，寒夜近卷末，与本卷不合，见 042 课备考。卷内课号已按此编定，音轨、主图、书法栏皆随号，不重排。</p></div>
</div>
<footer><span>{BOOK}</span><span>已刊 {len(lessons)} 课 · <a href="mulu.html" style="color:#9b2d20">目录</a></span></footer>
</div></body></html>
"""


def mulu_html(lessons):
    rows = []
    for d in lessons:
        poem = "".join(d["lines"])
        py = " ".join(y for _, line in [py_line(x) for x in d["lines"]] for y in line)
        rows.append(
            f'<tr data-no="{d["no"]}" data-kind="{"qijue" if d["no"] <= 96 else ("wujue" if d["no"] <= 135 else "qilv")}" data-sec="{d["sec"]}" '
            f'data-ac="{d["author"]}" data-poem="{poem}" data-py="{py}" data-t="{d["title"]}">'
            f'<td class="c-no">{d["no"]:03d}</td>'
            f'<td class="c-title"><a href="lesson{d["no"]:03d}.html">{d["title"]}</a></td>'
            f'<td class="c-sec">{d["sec"]}</td>'
            f'<td class="c-sur">{poem[:14]}…</td></tr>')
    body = "\n".join(rows)
    return f"""<!doctype html>
<html lang="zh-Hans"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>目录 · {BOOK}</title>
<link rel="stylesheet" href="base.css"><link rel="stylesheet" href="theme.css">{CSS}</head>
<body><div class="page">
<div class="top"><span>{BOOK}</span><span>目录</span></div>
<h1>目 录</h1>
<div class="byline">卷一 七绝 {len([d for d in lessons if d["no"] <= 96]):03d} 课 · 卷二 五绝 {len([d for d in lessons if 96 < d["no"] <= 135]):03d} 课 · 卷三 七律 {len([d for d in lessons if d["no"] > 135]):03d} 课</div>

<div class="qbar">
  <input id="q" type="search" class="qin" placeholder="查诗题、诗人、诗句或课号：春 ／ 朱熹 ／ 12 ／ 第12课" autocomplete="off" aria-label="查询目录">
  <div class="qchips">
    <button class="qchip on" data-kind="">全部</button>
    <a class="qchip qlink" href="index.html">卷首</a>
  </div>
  <div class="qstat"><span id="cnt">命中 {len(lessons)} 课</span><span id="qclear" class="qclear">清空</span></div>
</div>

<table class="mtab">
<thead><tr><th>课</th><th>诗题</th><th>卷</th><th>首句</th></tr></thead>
<tbody id="mtb">{body}</tbody>
</table>
<p id="empty" class="empty">没有对上的课。可只打一个字，或换课号（12 ／ 第12课）。</p>
<footer><span>{BOOK}</span><span><a href="index.html" style="color:#9b2d20">卷首</a></span></footer>
</div>
<script>{MULU_JS}</script>
</body></html>
"""


def main():
    os.makedirs(os.path.join(DOCS, "img"), exist_ok=True)
    os.makedirs(os.path.join(DOCS, "audio"), exist_ok=True)
    lessons = load()
    for d in lessons:
        open(os.path.join(DOCS, "lesson%03d.html" % d["no"]), "w", encoding="utf-8").write(lesson_html(d))
        print("ok", "%03d" % d["no"], d["title"])
    open(os.path.join(DOCS, "index.html"), "w", encoding="utf-8").write(index_html(lessons))
    open(os.path.join(DOCS, "mulu.html"), "w", encoding="utf-8").write(mulu_html(lessons))
    miss = [f'{d["no"]:03d}' for d in lessons
            if not os.path.exists(os.path.join(DOCS, "img", "lesson%03d.png" % d["no"]))]
    print("index:", len(lessons), "课", "| 缺主图:", "无" if not miss else " ".join(miss))


if __name__ == "__main__":
    main()
