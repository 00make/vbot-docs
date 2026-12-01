# -*- coding: utf-8 -*-
"""Regenerate all 20 HTML pages from the module Markdown (four-way sync tool).

Requires: pip install markdown
Run from repo root:  python tools/sitegen/gen_html.py
"""
import html as html_mod
import json
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent.parent
TMP = Path(__file__).resolve().parent

CONTRACT = (TMP / "lesson_contract.css").read_text(encoding="utf-8")
BASE = (TMP / "lesson_base.css").read_text(encoding="utf-8")
INDEX_CSS = (TMP / "index_style.css").read_text(encoding="utf-8")
ROOT_CSS = (TMP / "root_index.css").read_text(encoding="utf-8")

EXTRA_LESSON = """
img{max-width:100%;border-radius:var(--radius)}
p>img{border:1px solid var(--border);display:block;margin:18px auto 6px}
p>img+em,figure+em{display:block;text-align:center;font-size:13px;color:var(--muted)}
blockquote{border-left:4px solid var(--tip-bd);background:var(--tip-bg);border-radius:0 var(--radius) var(--radius) 0;padding:10px 18px;margin:20px 0;font-size:15px}
blockquote p{margin:6px 0}
video{border-radius:var(--radius);border:1px solid var(--border);background:#000}
pre.mermaid{background:var(--card);border:1px dashed var(--accent);color:var(--muted);font-size:12.5px}
pre.mermaid::before{content:"流程图源码（mermaid）";display:block;font-size:11px;color:var(--accent);margin-bottom:6px;font-family:var(--font-body)}
hr{border:none;border-top:1px solid var(--border);margin:32px 0}
mjx-container{overflow-x:auto;max-width:100%}
"""

MODULES = [
    dict(dir="01-getting-started", no="01", brand="VBOT DEV 快速开始", name="快速开始",
         hero="快速开始：从开箱到让机器狗安全迈出第一步",
         intro="三课打通「认识平台 → 网络接入 → 官方 Recipes 站起/趴下」的完整入门链路。面向人类开发者与 AI Coding Agent 双读者，全部接口锚定官方 vbot-lab 事实源。",
         lessons=[
            ("1.0-vbot-dev-overview.md", "lesson_01.html", "1.0 走进 VBOT 大头 DEV"),
            ("1.1-unboxing-and-network.md", "lesson_02.html", "1.1 开箱与网络接入"),
            ("1.2-hello-world-motion.md", "lesson_03.html", "1.2 Hello World 运动"),
         ]),
    dict(dir="02-architecture-comm", no="02", brand="VBOT DEV 架构通信", name="架构拓扑与通信机制",
         hero="架构与通信：双脑分工、Aorta 主干道与开发环境",
         intro="三课讲透「双脑硬件边界 → Aorta (Zenoh) 48 路由与 ROS 2 本机 bridge → 开发容器、五步部署与 AI Coding 工作流」。",
         lessons=[
            ("2.1-dual-brain-architecture.md", "lesson_01.html", "2.1 双脑硬件架构"),
            ("2.2-zenoh-and-ros2-bridge.md", "lesson_02.html", "2.2 Aorta 与 ROS 2"),
            ("2.3-dev-environment-setup.md", "lesson_03.html", "2.3 开发环境与 AI Coding"),
         ]),
    dict(dir="03-embodied-agent", no="03", brand="VBOT DEV 具身智能", name="具身智能体开发",
         hero="具身智能：RCP 编排、感知数据流与语音 MCP",
         intro="三课覆盖「RCP DAG 编舞与声光并发 → 相机/雷达/骨骼/SLAM 感知 → ASR/TTS/本地音频与 HTTP MCP 集成」，工作坊主线全部在此。",
         lessons=[
            ("3.1-motion-control-and-rcp.md", "lesson_01.html", "3.1 运控进阶与 RCP 编排"),
            ("3.2-perception-data-streams.md", "lesson_02.html", "3.2 感知数据流"),
            ("3.3-ai-native-multimodal.md", "lesson_03.html", "3.3 语音·音频·MCP 集成"),
         ]),
    dict(dir="04-hardware-recipes", no="04", brand="VBOT DEV 硬件与案例", name="硬件改装与标杆案例",
         hero="硬件与案例：官方图纸改装、六大黑客松项目与工作坊蓝图",
         intro="三课覆盖「规格/兼容矩阵/URDF → 官方背部孔位与机械臂转接板 → 六大黑客松案例 + health-monitor 官方样板 + DDC 2026 工作坊蓝图」。",
         lessons=[
            ("4.1-specs-and-constraints.md", "lesson_01.html", "4.1 规格与核心约束"),
            ("4.2-hardware-modifications.md", "lesson_02.html", "4.2 硬件改装与转接板"),
            ("4.3-hackathon-blueprints.md", "lesson_03.html", "4.3 案例与工作坊蓝图"),
         ]),
    dict(dir="05-diagnostics-faq", no="05", brand="VBOT DEV 诊断与安全", name="故障诊断与安全指南",
         hero="诊断与安全：分层只读排障与生产级自启动",
         intro="两课收官：「官方四层诊断（inventory/sdk/device/sample）与现场 FAQ → 物理急停、有界控制与 vbot 用户 flock 自启动」。",
         lessons=[
            ("5.1-four-layer-diagnostics.md", "lesson_01.html", "5.1 分层只读诊断"),
            ("5.2-safety-and-guardrails.md", "lesson_02.html", "5.2 安全规约与自启动"),
         ]),
]

SAFETY_LABEL = {
    "informational": "信息型", "read_only": "只读", "motion_control": "运动控制",
    "hardware_engineering": "硬件工程", "safety_critical": "安全关键", "agent_extension": "Agent 扩展",
}

HERO_IMG = {
    "01-getting-started/lesson_01.html": "../assets/01-brand-hardware/vbot-dog-dev.jpg",
    "01-getting-started/lesson_02.html": "../assets/08-official-diagrams/wired-connection.jpg",
    "02-architecture-comm/lesson_01.html": "../assets/01-brand-hardware/vbot-dog-photo-1.jpg",
    "02-architecture-comm/lesson_03.html": "../assets/02-simulation/vbot-viewer-editor.jpg",
    "04-hardware-recipes/lesson_02.html": "../assets/08-official-diagrams/arm-installation.jpg",
    "04-hardware-recipes/lesson_03.html": "../assets/04-cases-linbot/02-photo-聆灵陪诊现场.jpg",
}

COPY_JS = """
document.querySelectorAll('.codewrap').forEach(function(w){
  var b=document.createElement('button');b.className='copy';b.textContent='复制';
  b.onclick=function(){
    var c=w.querySelector('pre code')||w.querySelector('pre');
    navigator.clipboard.writeText(c.innerText).then(function(){
      b.textContent='已复制';setTimeout(function(){b.textContent='复制';},1500);
    });
  };
  w.appendChild(b);
});
"""

MATHJAX = """
<script>
window.MathJax={tex:{inlineMath:[['$','$'],['\\\\(','\\\\)']]},options:{skipHtmlTags:['script','noscript','style','textarea','pre','code']}};
</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
"""


def protect_blocks(text):
    """Protect raw <video> blocks and fenced code from markdown mangling."""
    store = {}

    def stash(m):
        key = f"VBOTRAWBLOCK{len(store)}END"
        store[key] = m.group(0)
        return f"\n\n{key}\n\n"

    text = re.sub(r"<video\b.*?</video>", stash, text, flags=re.S)
    return text, store


def restore_blocks(html_text, store):
    for key, raw in store.items():
        html_text = html_text.replace(f"<p>{key}</p>", raw).replace(key, raw)
    return html_text


def strip_leading_emoji(s):
    return re.sub(r"^[^\w一-鿿]+", "", s).strip()


def clean_toc_title(s):
    s = strip_leading_emoji(s)
    s = re.sub(r"^[一二三四五六七八九十]+、\s*", "", s)
    return s


def md_to_body(md_text):
    # frontmatter
    fm = {}
    m = re.match(r"^---\n(.*?)\n---\n", md_text, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                fm[k.strip()] = v.strip().strip('"')
        md_text = md_text[m.end():]
    # talk blockquote (first blockquote containing 直播口播导语)
    talk_html = ""
    tm = re.search(r"^> 🎙️ \*\*【直播口播导语】\*\*\s*\n((?:>.*\n)+)", md_text, re.M)
    if tm:
        talk_md = "\n".join(l[2:] if l.startswith("> ") else l[1:] for l in tm.group(0).splitlines()[1:])
        talk_body = markdown.markdown(talk_md, extensions=["tables"])
        talk_html = ('<details class="talk">\n<summary>🎙️ 展开直播口播导语</summary>\n'
                     f'<div class="body">\n{talk_body}\n</div>\n</details>')
        md_text = md_text[:tm.start()] + md_text[tm.end():]
    # h1
    hm = re.search(r"^# (.+)$", md_text, re.M)
    h1 = hm.group(1).strip()
    md_text = md_text[:hm.start()] + md_text[hm.end():]
    # drop standalone --- separators (keep table rows etc.)
    md_text = re.sub(r"^---\s*$", "", md_text, flags=re.M)
    md_text, store = protect_blocks(md_text)
    body = markdown.markdown(md_text, extensions=["tables", "fenced_code", "sane_lists"])
    body = restore_blocks(body, store)
    # h2 ids + toc
    toc = []

    def h2sub(m):
        title = re.sub(r"<[^>]+>", "", m.group(1))
        toc.append((f"s{len(toc)+1}", clean_toc_title(title)))
        return f'<h2 id="s{len(toc)}">{m.group(1)}</h2>'

    body = re.sub(r"<h2>(.*?)</h2>", h2sub, body, flags=re.S)
    # code wrap + lang label
    def presub(m):
        lang = m.group(1)
        inner = m.group(0)
        if lang == "mermaid":
            return inner.replace('<pre><code class="language-mermaid">', '<pre class="mermaid"><code>', 1)
        label = f'<span class="lang">{lang}</span>' if lang else ""
        return f'<div class="codewrap">{label}{inner}</div>'

    body = re.sub(r'<pre><code(?: class="language-([\w+-]+)")?>.*?</code></pre>',
                  lambda m: presub(m) if 'language-mermaid' not in m.group(0) else m.group(0).replace('<pre><code class="language-mermaid">', '<pre class="mermaid"><code>', 1),
                  body, flags=re.S)
    # blockquote callouts
    def bqsub(m):
        inner = m.group(1)
        cls = ""
        if "⚠" in inner or "[!CAUTION]" in inner or "警示" in inner:
            cls = " warn"
        if "[!IMPORTANT]" in inner or "绝对准则" in inner or "红线" in inner:
            cls = " danger"
        if "✅" in inner:
            cls = " ok"
        inner = inner.replace("<p>[!CAUTION]</p>", "").replace("<p>[!IMPORTANT]</p>", "")
        inner = re.sub(r"\[!(CAUTION|IMPORTANT)\]\s*(<br\s*/?>)?", "", inner)
        return f'<div class="callout{cls}">{inner}</div>'

    body = re.sub(r"<blockquote>\s*(.*?)\s*</blockquote>", bqsub, body, flags=re.S)
    # image lazy loading
    body = body.replace("<img ", '<img loading="lazy" ')
    # md links -> html lesson links
    return fm, h1, talk_html, toc, body


def rel_map(mod_idx, les_idx):
    """map any md relative path (from repo root perspective) to target html"""
    mapping = {}
    for mi, mod in enumerate(MODULES):
        mapping[f"{mod['dir']}/index.md"] = f"{mod['dir']}/index.html"
        for li, (mdname, htmlname, _) in enumerate(mod["lessons"]):
            mapping[f"{mod['dir']}/{mdname}"] = f"{mod['dir']}/{htmlname}"
    mapping["README.md"] = "index.html"
    return mapping


MD_MAP = rel_map(None, None)


def fix_links(body, src_dir):
    def repl(m):
        href = m.group(1)
        if href.startswith(("http://", "https://", "#", "mailto:")):
            return m.group(0)
        path, _, anchor = href.partition("#")
        if not path:
            return m.group(0)
        # resolve relative to src_dir -> repo-root-relative
        parts = (src_dir + "/" + path).split("/")
        stack = []
        for p in parts:
            if p in ("", "."):
                continue
            if p == "..":
                if stack:
                    stack.pop()
            else:
                stack.append(p)
        target = "/".join(stack)
        if target in MD_MAP:
            target = MD_MAP[target]
        # make relative from src_dir
        src_parts = src_dir.split("/") if src_dir else []
        t_parts = target.split("/")
        i = 0
        while i < min(len(src_parts), len(t_parts) - 1) and src_parts[i] == t_parts[i]:
            i += 1
        rel = "/".join([".."] * (len(src_parts) - i) + t_parts[i:])
        if anchor:
            # md heading anchors won't exist; drop unless it's an html anchor we keep
            rel += "#" + anchor if anchor.startswith(("s", "top", "path", "specs", "cases")) else ""
        return f'href="{rel}"'

    return re.sub(r'href="([^"]+)"', repl, body)


def footer_nav(mi, li):
    mod = MODULES[mi]
    items = []
    # prev
    if li > 0:
        prev = mod["lessons"][li - 1]
        items.append(f'<a href="{prev[1]}"><span class="dir">← 上一课</span><span class="ttl">{prev[2]}</span></a>')
    elif mi > 0:
        pm = MODULES[mi - 1]
        prev = pm["lessons"][-1]
        items.append(f'<a href="../{pm["dir"]}/{prev[1]}"><span class="dir">← 上一模块最后一课</span><span class="ttl">{prev[2]}</span></a>')
    items.append('<a class="home-link" href="index.html"><span class="dir">📚</span><span class="ttl">模块目录</span></a>')
    # next
    if li < len(mod["lessons"]) - 1:
        nxt = mod["lessons"][li + 1]
        items.append(f'<a href="{nxt[1]}"><span class="dir">下一课 →</span><span class="ttl">{nxt[2]}</span></a>')
    elif mi < len(MODULES) - 1:
        nm = MODULES[mi + 1]
        nxt = nm["lessons"][0]
        items.append(f'<a href="../{nm["dir"]}/{nxt[1]}"><span class="dir">下一模块 →</span><span class="ttl">{nxt[2]}</span></a>')
    else:
        items.append('<a href="../index.html"><span class="dir">🎓 恭喜通关 →</span><span class="ttl">返回课程首页</span></a>')
    return '<footer class="nav">\n' + "\n".join(items) + "\n</footer>"


def gen_lesson(mi, li):
    mod = MODULES[mi]
    mdname, htmlname, short = mod["lessons"][li]
    src = ROOT / mod["dir"] / mdname
    md_text = src.read_text(encoding="utf-8")
    fm, h1, talk, toc, body = md_to_body(md_text)
    body = fix_links(body, mod["dir"])
    # remove trailing "下一课/下一模块" paragraph (footer covers it)
    body = re.sub(r"<p>(?:运动类 DAG 执行前[^<]*?)?下一(?:课|模块|章)[:：].*?</p>\s*$", "", body, flags=re.S)
    toc_html = "\n".join(f'    <li><a href="#{sid}">{html_mod.escape(t)}</a></li>' for sid, t in toc)
    safety = SAFETY_LABEL.get(fm.get("safety_level", ""), "只读")
    hero = HERO_IMG.get(f"{mod['dir']}/{htmlname}")
    hero_html = f'\n  <img class="hero-img" src="{hero}" alt="" loading="lazy">' if hero else ""
    lesson_no = f"Lesson {li+1:02d}"
    title = re.sub(r"<[^>]+>", "", h1)
    needs_math = ("$$" in body) or ("\\(" in body) or ("\\vec" in body)
    page = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html_mod.escape(title)} | {mod['brand']}</title>
<style>
{CONTRACT}
{BASE}
{EXTRA_LESSON}
</style>
{MATHJAX if needs_math else ""}
</head>
<body>

<nav class="toc" id="nav">
  <div class="brand">{mod['brand']}</div>
  <div class="sub">模块 {mod['no']} · {lesson_no}</div>
  <ol>
{toc_html}
  </ol>
  <a class="home" href="index.html">← 返回目录</a>
</nav>

<main>
<div class="wrap">

<header class="lesson">
  <div class="badges">
    <span class="badge no">{lesson_no}</span>
    <span class="badge safe">安全级别：{safety}</span>
    <span class="badge ver">应用基准 V1.6.0-15 / -17</span>
  </div>
  <h1>{h1}</h1>
  <p class="meta">唯一官方事实源：<a href="https://github.com/VitaDynamics/vbot-lab">VitaDynamics/vbot-lab</a>（release/V1.6.0）· 源文档 <a href="{mdname}">{mdname}</a></p>{hero_html}
</header>

{talk}

{body}

{footer_nav(mi, li)}

</div>
</main>

<script>
{COPY_JS}
</script>
</body>
</html>
"""
    (ROOT / mod["dir"] / htmlname).write_text(page, encoding="utf-8")
    return len(toc)


CARD_DESC = {
    "1.0-vbot-dev-overview.md": ("产品全景、官方家庭场景演示、产品口径与官方传感器规格、消费版 vs DEV 的开发者入口差异、vbot-lab 开发资产地图。", ["概念讲解", "对比选型"]),
    "1.1-unboxing-and-network.md": ("官方有线直连示意与静态 IP 规划、Vbot App Wi-Fi 配网、SSH 首登/改密/免密、设备 shell 环境与首次只读收数。", ["操作步骤", "故障排查"]),
    "1.2-hello-world-motion.md": ("官方 recipes 三步走：device-info 自检 → subscribe-state 只读状态 → locomotion 站起/趴下安全流程与速度接口边界。", ["代码实战", "运动安全"]),
    "2.1-dual-brain-architecture.md": ("计算板与网关板分工、为什么没有 wlan0、URDF 关节表与 Vbot Viewer 的正确定位。", ["概念讲解", "硬件边界"]),
    "2.2-zenoh-and-ros2-bridge.md": ("48 条开放路由 + 25 个 service + RCP action 全景、FlatBuffers/aorta_msgs 类型系统、Python/C++ SDK 标准接入与 CLI 探针。", ["接口全景", "SDK 接入"]),
    "2.3-dev-environment-setup.md": ("开发容器、五步 Python 部署法、离线 Bazel、vbot-lab + Claude Code/Codex Skills 工作流、Viewer/Foxglove 联调。", ["环境搭建", "AI Coding"]),
    "3.1-motion-control-and-rcp.md": ("DagPresetRef 与自定义 DagSpec、编舞调节奏的工程正解、四大官方资源库、表情灯效并发与摸头互动。", ["编排实战", "运动安全"]),
    "3.2-perception-data-streams.md": ("H.265 相机流与 JPEG 单帧、检测与 17 点骨骼（logit→sigmoid）、电池/IMU/点云、SLAM 全流程、Web 桥接最小链路。", ["感知数据", "只读为主"]),
    "3.3-ai-native-multimodal.md": ("ASR 文本订阅与本地离线语音控制、TTS/音量/PCM 音乐播放、HTTP MCP 端到端注册与设备 Skill/AGENTS.md 注入。", ["核心章节", "Agent 扩展"]),
    "4.1-specs-and-constraints.md": ("产品口径与官方传感器规格、版本兼容矩阵、官方 URDF/STL 模型、算力隔离工程建议。", ["规格约束", "硬件工程"]),
    "4.2-hardware-modifications.md": ("官方背部孔位 PDF 与机械臂转接板 STEP、紧固件清单、3D 打印建议、机械臂供电通信与外挂算力板路线。", ["官方图纸", "硬件工程"]),
    "4.3-hackathon-blueprints.md": ("六大黑客松案例深度复盘、health-monitor 官方生产级样板、DDC 2026 一小时工作坊主线与进阶蓝图。", ["案例复盘", "工作坊蓝图"]),
    "5.1-four-layer-diagnostics.md": ("官方四层只读诊断（inventory/sdk/device/sample）、症状对照表、现场 FAQ 与应用错误 JSON 判读。", ["排障方法", "只读诊断"]),
    "5.2-safety-and-guardrails.md": ("物理急停至上、有界控制三铁律、以 vbot 身份运行的 init.sh + flock 单实例开机自启动全流程。", ["安全关键", "生产部署"]),
}


def gen_module_index(mi):
    mod = MODULES[mi]
    cards = []
    for li, (mdname, htmlname, short) in enumerate(mod["lessons"]):
        desc, tags = CARD_DESC[mdname]
        meta = "".join(f"<span>{t}</span>" for t in tags)
        cards.append(f"""  <a class="card" href="{htmlname}">
    <span class="no">Lesson {li+1:02d}</span>
    <h3>{short}</h3>
    <p>{desc}</p>
    <div class="meta">{meta}</div>
    <span class="go">开始学习 →</span>
  </a>""")
    prev_link = (f'<a href="../{MODULES[mi-1]["dir"]}/index.html">← 上一模块：{MODULES[mi-1]["no"]} {MODULES[mi-1]["name"]}</a>'
                 if mi > 0 else '<a href="../index.html">← 返回课程首页</a>')
    next_link = (f'<a href="../{MODULES[mi+1]["dir"]}/index.html">下一模块：{MODULES[mi+1]["no"]} {MODULES[mi+1]["name"]} →</a>'
                 if mi < len(MODULES) - 1 else '<a href="../index.html">🎓 返回课程首页 →</a>')
    page = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{mod['brand']} · 网页版教程</title>
<style>
{INDEX_CSS}
</style>
</head>
<body>
<div class="wrap">

<header class="hero">
  <div class="kicker">VBOT DEV · 网页版教程</div>
  <h1>{mod['hero']}</h1>
  <p>{mod['intro']}</p>
  <div class="badges">
    <span class="badge">{len(mod['lessons'])} 课</span>
    <span class="badge">应用基准 V1.6.0-15 / -17</span>
    <span class="badge">Aorta (Zenoh) + ROS 2 本机 bridge</span>
  </div>
</header>

<h2>课程目录</h2>

<div class="cards">
{chr(10).join(cards)}
</div>

<h2>开始之前</h2>

<ul class="check">
  <li>唯一官方事实源：<a href="https://github.com/VitaDynamics/vbot-lab">VitaDynamics/vbot-lab</a>（开发分支 release/V1.6.0），接口字段以其文档与 schemas/ 为准</li>
  <li>用 Claude Code / Codex 开发时优先加载官方 Skills：vbot-dev-setup / vbot-app-dev / vbot-diagnose</li>
  <li>准备至少 2m × 2m 平整开阔场地，运动测试必须有人监护</li>
  <li>具身开发第一准则：<b>软件急停永远不能替代物理急停开关</b></li>
</ul>

<div class="callout">
  <span class="t">🤖 AI Agent 协作规约</span>
  先查 <a href="../catalog/capabilities.json">capabilities.json</a> 能力索引，再读 vbot-lab 接口文档与 Schema；未带 --execute 只打印运行计划，运动须 --confirm-motion，音视频采集须 --consent。详见 <a href="../AGENTS.md">AGENTS.md</a>。
</div>

<footer class="page">
  {prev_link}
  {next_link}
</footer>

</div>
</body>
</html>
"""
    (ROOT / mod["dir"] / "index.html").write_text(page, encoding="utf-8")


def gen_root_index():
    sidebar = []
    for mod in MODULES:
        links = "\n".join(f'    <a href="{mod["dir"]}/{h}">{s}</a>' for _, h, s in mod["lessons"])
        sidebar.append(f"""  <details open>
    <summary>{mod['no']} {mod['name']}</summary>
    <a href="{mod['dir']}/index.html">模块首页</a>
{links}
  </details>""")
    steps = []
    for mod in MODULES:
        for _, h, s in mod["lessons"]:
            steps.append(f'  <li><a href="{mod["dir"]}/{h}">{s}</a><span class="mod">模块 {mod["no"]} · {mod["name"]}</span></li>')
    cards = []
    card_p = {
        "01": "从认识平台、网络接入到官方 Recipes 站起/趴下，三课打通入门链路。",
        "02": "双脑硬件边界、Aorta 48 路由与 ROS 2 本机 bridge、开发容器与 AI Coding 工作流。",
        "03": "RCP 编舞编排、多传感器感知、语音/本地音频与 HTTP MCP 工具集成。",
        "04": "规格与兼容矩阵、官方背部孔位与转接板 CAD、六大案例与 DDC 工作坊蓝图。",
        "05": "官方四层只读诊断与现场 FAQ、安全铁律与 flock 开机自启动。",
    }
    for mod in MODULES:
        cards.append(f"""  <a class="card" href="{mod['dir']}/index.html">
    <span class="no">{mod['no']}</span>
    <h3>{mod['name']}</h3>
    <p>{card_p[mod['no']]}</p>
    <div class="meta"><span>{len(mod['lessons'])} 课</span></div>
    <span class="go">进入模块 →</span>
  </a>""")
    page = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>VBOT 大头 DEV 开发者知识库 · 网页版教程</title>
<style>
{ROOT_CSS}
</style>
</head>
<body>
<div class="layout">

<nav class="sidebar" aria-label="课程目录">
  <div class="brand">VBOT DEV<span>开发者知识库 · 5 模块 14 课</span></div>
  <a class="home" href="#top">🏠 首页导读</a>
  <a class="home" href="#path">🧭 通关 14 步</a>
  <a class="home" href="#specs">📊 规格速查</a>
  <a class="home" href="#cases">🏆 黑客松标杆案例</a>
{chr(10).join(sidebar)}
  <details>
    <summary>📦 资源与规约</summary>
    <a href="README.md">文档库总纲 README</a>
    <a href="AGENTS.md">AI Agent 任务路由规约</a>
    <a href="catalog/capabilities.json">20 项能力索引 JSON</a>
    <a href="https://github.com/VitaDynamics/vbot-lab">官方事实源 vbot-lab</a>
    <a href="https://forum.vbot.cn/">开发者社区 forum.vbot.cn</a>
  </details>
</nav>

<div class="main" id="top">
<div class="wrap">

<header class="hero">
  <div class="hero-grid">
    <div>
      <div class="kicker">VBOT 大头 DEV · 开发者知识库</div>
      <h1>欢迎来到 VBOT 大头 DEV 具身智能开发教程</h1>
      <p>面向具身智能极客、机器人创客、高校科研团队，以及 AI Coding Agent（Claude Code / Codex / Cursor）的全景入门与实战指南。五个模块、十四课，从开箱到整机实战。唯一官方事实源：<b>VitaDynamics/vbot-lab</b>。</p>
      <div class="badges">
        <span class="badge">5 模块 · 14 课</span>
        <span class="badge">应用 V1.6.0-15 / -17</span>
        <span class="badge">SDK edu-sdk-2026.10.31</span>
        <span class="badge">Aorta (Zenoh) 48 路由 + ROS 2 本机 bridge</span>
        <span class="badge">128 TOPS 板载算力</span>
      </div>
    </div>
    <div class="hero-video">
      <video controls muted playsinline preload="none" poster="assets/videos/posters/vbot-dev-promo.jpg" aria-label="VBOT 官方家庭场景演示视频">
        <source src="assets/videos/vbot-dev-promo.mp4" type="video/mp4">
        你的浏览器不支持 HTML5 视频，请 <a href="assets/videos/vbot-dev-promo.mp4">下载观看</a>。
      </video>
      <div class="cap">官方家庭场景演示：喂猫 · 开窗帘 · 收纳玩具 · 操作洗衣机</div>
    </div>
  </div>
</header>

<div class="mission">
  <span class="t">🎓 教学范式</span>
  案例先导 ➔ 双脑地基 ➔ Agent-Native 编排 ➔ 硬件改装 ➔ 分层排障 —— 人类极客直播讲授与大模型机器自动路由双驱动。
</div>

<div class="cards">
  <a class="card" href="https://github.com/VitaDynamics/vbot-lab">
    <span class="no">官方</span>
    <h3>vbot-lab 开发工作区</h3>
    <p>唯一官方事实源：Skills / 能力索引 / Aorta Python &amp; C++ SDK / Schema / Recipes / Blueprints / URDF。开发分支 release/V1.6.0。</p>
    <span class="go">前往 GitHub →</span>
  </a>
  <a class="card" href="https://forum.vbot.cn/">
    <span class="no">社区</span>
    <h3>Vbot 超能社区</h3>
    <p>帮助反馈 / 技能开发与 AI Agent / 灵感与建议板块。技术支持邮箱 vbot-edu@vbot.cn（附设备 SN，勿公开发布）。</p>
    <span class="go">进入社区 →</span>
  </a>
  <a class="card" href="04-hardware-recipes/lesson_03.html">
    <span class="no">DDC 2026</span>
    <h3>一小时实战工作坊</h3>
    <p>主线必做：自定义舞蹈编排（调节奏 + 配音乐）+ 本地音频/离线语音控制；进阶：Web AR 金币游戏 / 语音点餐 MCP（含离线 Mock 兜底）。</p>
    <span class="go">查看工作坊蓝图 →</span>
  </a>
</div>

<p class="lead">保姆级全流程覆盖：开箱接线、静态 IP 与 SSH 免密 → 官方 Recipes 自检与站起/趴下 → 双脑边界与 Aorta 48 路由、ROS 2 本机 bridge → 开发容器、五步部署与 Claude Code/Codex Skills 工作流 → RCP DAG 编舞与声光并发 → 相机/雷达/17 点骨骼/SLAM 感知 → ASR/TTS/本地 PCM 与 HTTP MCP 端到端接入 → 官方背部孔位图纸与机械臂转接板 → 六大黑客松案例与 health-monitor 官方样板 → 四层只读诊断与 flock 开机自启动收官。</p>

<h2 id="path">通关 14 步</h2>
<p class="src">新手按序通关；做项目时按需跳读——控制代码看 03，硬件改装看 04，排障看 05。</p>
<ol class="steps">
{chr(10).join(steps)}
</ol>

<h2>选择模块</h2>
<div class="cards">
{chr(10).join(cards)}
</div>

<h2 id="specs">规格速查</h2>
<div class="specs">
  <div class="spec"><div class="k">算力平台</div><div class="v">地瓜 S100P · 128 TOPS @ INT8</div></div>
  <div class="spec"><div class="k">CPU</div><div class="v">8 核 ARM64</div></div>
  <div class="spec"><div class="k">关节电机</div><div class="v">14 × VGeer · 峰值 24.5 N·m</div></div>
  <div class="spec"><div class="k">激光雷达</div><div class="v">16 线 · 0.2–40 m · 360°×40.5°</div></div>
  <div class="spec"><div class="k">双目模组</div><div class="v">1920×1080 · 150°×80° · 基线 70 mm</div></div>
  <div class="spec"><div class="k">红外摄像头</div><div class="v">腹部 · 1536×1160 · 88°×68°</div></div>
  <div class="spec"><div class="k">负载能力</div><div class="v">额定 5 kg / 极限 12 kg（产品口径）</div></div>
  <div class="spec"><div class="k">电池</div><div class="v">594 Wh 内置动力锂电池 · 固定安装 · /bms_state 读电量</div></div>
  <div class="spec"><div class="k">通信主干</div><div class="v">Aorta (Zenoh) 48 路由 + 25 service + RCP action</div></div>
  <div class="spec"><div class="k">ROS 2 bridge</div><div class="v">Humble · 仅设备本机 · Domain 178</div></div>
  <div class="spec"><div class="k">网络</div><div class="v">有线 192.168.126.2 · Wi-Fi 经 App 配网 · UWB</div></div>
  <div class="spec"><div class="k">SDK</div><div class="v">edu-sdk-2026.10.31 · Python/C++ (ABI 13)</div></div>
</div>
<p class="src">传感器参数来源：<a href="https://github.com/VitaDynamics/vbot-lab/blob/main/docs/hardware/quadruped-common/sensors.zh-CN.md">vbot-lab 官方传感器规格</a> · 产品口径见 <a href="01-getting-started/lesson_01.html">1.0 课</a>。SSH 入口 <code>vbot@192.168.126.2</code>（普通用户，未开放 root/sudo）。</p>

<h2 id="cases">黑客松标杆案例</h2>
<div class="cases">
  <a class="case" href="04-hardware-recipes/lesson_03.html">
    <img src="assets/04-cases-linbot/04-cover-为什么做一只AI陪诊机器狗.jpg" alt="聆灵陪诊机器狗" loading="lazy">
    <div class="body"><h3>聆灵 LinBot · 医院陪诊</h3><p>导医陪诊 + 智能药篮 + AED 急救响应，戴护士帽的“大头”。</p></div>
  </a>
  <a class="case" href="04-hardware-recipes/lesson_03.html">
    <img src="assets/05-cases-yogago/03-cover-为什么做一只瑜伽机器狗.jpg" alt="伽伽狗瑜伽机器狗" loading="lazy">
    <div class="body"><h3>伽伽狗 YogaGo · 瑜伽搭子</h3><p>下犬式、直立动作演示，本地语音特征匹配自定义唤醒词。</p></div>
  </a>
  <a class="case" href="04-hardware-recipes/lesson_03.html">
    <img src="assets/06-cases-moobie/05-cover-当四足机器人穿上3D打印外壳.jpg" alt="牛来芭比 3D 打印外壳" loading="lazy">
    <div class="body"><h3>牛来芭比 MooBie · 潮玩机甲</h3><p>3D 打印外壳 + 大模型情绪计算五环节，路演高人气。</p></div>
  </a>
  <a class="case" href="04-hardware-recipes/lesson_03.html">
    <img src="assets/07-cases-other/02-photo-她的视界多体协作.jpg" alt="她的视界多体协作" loading="lazy">
    <div class="body"><h3>她的视界 · 多体协作</h3><p>四足与人形机器人同台协作的现场实拍。</p></div>
  </a>
  <a class="case more" href="04-hardware-recipes/lesson_03.html">全部 6 大案例深度复盘<br>（含 PoopSense、小安搜救）+ DDC 工作坊蓝图 →</a>
</div>

<h2>阅读方式</h2>
<ul class="check">
  <li>新手按 01 → 02 → 03 → 04 → 05 顺序学习；每课页脚可上一课/下一课连续阅读</li>
  <li>做项目时按需跳读：控制代码看 03，硬件改装看 04，排障看 05</li>
  <li>配合 <code>AGENTS.md</code> 与 <a href="catalog/capabilities.json">capabilities.json</a> 把教程喂给 Claude Code / Codex，并加载 vbot-lab 官方 Skills</li>
</ul>

<div class="callout tip">
  <span class="t">🤖 AI Agent 协作规约</span>
  事实第一：接口与字段以 vbot-lab 文档、schemas/ 和 <a href="catalog/capabilities.json">capabilities.json</a> 为准，严禁臆造 Topic；离线安全优先：默认预览，仅显式 <code>--execute</code> 与 <code>--confirm-motion</code> 才下发物理运动；高负载推理建议 <code>taskset -c 2-7</code> 为运控留核心。
</div>

<div class="callout">
  <span class="t">⚠️ 安全红线</span>
  运动测试在开阔场地并有人监护，物理急停随时可用；电池为内置固定安装的动力锂电池，电量经 <code>/bms_state</code> 读取，充电用官方充电器。板端 <code>vbot</code> 为普通用户，未开放 root/sudo。
</div>

<footer class="page">
  <span>源文档：<code>vbot-docs/</code> · 风格契约 v1（飞书蓝）</span>
  <span><a href="https://github.com/VitaDynamics/vbot-lab">官方 vbot-lab</a> · <a href="https://forum.vbot.cn/">开发者社区</a> · VBOT DEV 开发者教程</span>
</footer>

</div>
</div>
</div>
</body>
</html>
"""
    (ROOT / "index.html").write_text(page, encoding="utf-8")


def main():
    count = 0
    for mi, mod in enumerate(MODULES):
        for li in range(len(mod["lessons"])):
            n = gen_lesson(mi, li)
            count += 1
            print(f"{mod['dir']}/{mod['lessons'][li][1]}  toc={n}")
        gen_module_index(mi)
        count += 1
        print(f"{mod['dir']}/index.html")
    gen_root_index()
    count += 1
    print("index.html")
    print(f"TOTAL {count} pages")


if __name__ == "__main__":
    main()
