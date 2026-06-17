# CLAUDE.md — Multi-Agents 项目规范

## 项目目录规范

每个产品是根目录下的一个**独立子目录**，结构统一：

```
{project-name}/
├── index.html          # HTML幻灯片（UI Designer 生成，单文件）
├── ppt-outline.md      # 文案大纲（可选）
└── export/
    ├── capture.py      # Playwright截图脚本
    ├── build_pptx.py   # PPTX组装脚本
    ├── requirements.txt
    └── slides/         # 生成的PNG截图（gitignored，可重新生成）
```

**命名约定：** 子目录名用 kebab-case 英文（如 `tarot-terminal-deck`、`japan-otaku-map`）

**禁止：** 将产品文件放在根目录或 `docs/`、`scripts/` 等通用目录下

**现有项目：**
- `tarot-terminal-deck/` — AI占卜师路演PPT
- `japan-otaku-map/` — 日本动漫地图路演PPT

---

## PPT 生成工作流

### 核心原则
**HTML 作为中间格式**，不直接生成 PPTX。HTML/CSS 对 AI 可控、效果好，最后截图转 PPTX。

### Agent 分工（并行启动）
| Agent | 任务 |
|---|---|
| UI Designer | 写完整 `index.html`（设计系统 + 全部幻灯片，**单文件**，不要拆分） |
| General-Purpose | 写 `export/capture.py` + `export/build_pptx.py` |

### 执行顺序
```
1. Explore Agent 收集产品信息（功能/技术栈/市场/团队）
2. 并行：UI Designer 写 HTML + General-Purpose 写导出脚本
3. pip install -r export/requirements.txt && playwright install chromium
4. 【审查循环】用 Playwright 截图逐张预览，发现问题直接修改 HTML，重复直到满意
5. python export/capture.py      # → export/slides/slide_01~12.png
6. python export/build_pptx.py   # → 最终 .pptx
```

### Playwright 审查循环（步骤4详解）

生成 HTML 后，**不要直接导出**，先用 Playwright 截图审查每张幻灯片，自动修复问题，循环至少 2 轮。

**审查脚本（内联执行，无需单独文件）：**
```python
from playwright.sync_api import sync_playwright
from pathlib import Path

html_path = "G:/multi-agents/tarot-terminal-deck/index.html"
url = "file:///" + str(Path(html_path).as_posix())

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1920, "height": 1080})
    page.goto(url)
    page.wait_for_timeout(1500)
    for i in range(1, 13):
        path = f"preview_slide_{i:02d}.png"
        page.screenshot(path=path)
        if i < 12:
            page.keyboard.press("ArrowRight")
            page.wait_for_timeout(1500)
    browser.close()
```

**每轮审查检查清单：**
- [ ] 中文字符是否正常渲染（无方块/乱码）
- [ ] 文字是否溢出卡片/幻灯片边界
- [ ] 数据图表（柱状图、同心圆、时间轴）比例是否正确
- [ ] 重要内容是否被遮挡或重叠
- [ ] 颜色对比度是否足够（暗色背景上的文字）
- [ ] 每张幻灯片信息密度是否合理（不过满也不过空）

**发现问题后：**
1. 直接修改 `index.html` 对应幻灯片的 HTML/CSS
2. 重新截图验证
3. 重复直到所有幻灯片通过检查清单
4. 通过后再执行 `capture.py` 正式导出

### 技术规格

**HTML 幻灯片**
- 每张 `<section class="slide">` 固定 1920×1080px
- 键盘左右导航，右下角页码

**capture.py**
```python
context = browser.new_context(device_scale_factor=2)  # retina
page.set_viewport_size({"width": 1920, "height": 1080})
url = "file:///" + str(Path(html_path).as_posix())    # Windows路径转换
time.sleep(1.5)  # 每张截图前等动画稳定
```

**build_pptx.py**
```python
prs.slide_width  = Cm(33.87)  # 16:9
prs.slide_height = Cm(19.05)
# 图片从(0,0)铺满，用空白布局 layout index=6
```

**依赖**：`playwright>=1.40.0`，`python-pptx>=0.6.21`

### 路演叙事结构（12张）
```
01 封面        产品名 + tagline + 视觉钩子
02 痛点        核心数据 + 三列现有方案失败原因
03 洞察        为什么这个方向是对的
04 产品Demo    用户旅程流程图 + 手机 mockup
05 核心功能    2×2 特性卡片
06 技术架构    流水线图 + 成本对比
07 市场机会    TAM/SAM/SOM + 竞争定位矩阵
08 商业模式    三档定价 + 收入结构
09 牵引力      关键指标 + 用户引言
10 路线图      4个季度里程碑时间轴
11 团队        创始人故事 + 技能
12 行动号召    QR码 + 具体 Ask + 结束语
```

### 视觉设计系统（赛博朋克暗色）
```css
--bg: #0a0a0f;  --text: #e8d5a3;
--amber: #fbbf24;    /* 标题、高亮 */
--cyberblue: #7dd3fc; /* 数据、流程 */
--violet: #a78bfa;   --green: #34d399;
```
- 标题：`Courier New` monospace，all-caps，letter-spacing 3px
- 中文正文：`Noto Sans SC`（Google Fonts）
- 特效：扫描线叠加层（5% 透明度）+ 粒子背景

### 常见问题
| 问题 | 解决 |
|---|---|
| Windows 路径截图失败 | `Path.as_posix()` 转 `file:///G:/...` |
| PowerShell 中文文件名乱码 | 仅终端显示问题，文件实际正确，忽略 |
| 截图截到动画中间态 | `time.sleep(1.5)` 等稳定 |
| PPTX 图片不铺满 | 图片从 `(0,0)` 开始，宽高等于幻灯片尺寸 |

### 注意
- 忽略项目里已有的旧版 PPT（可能过期）
- 先用 Explore Agent 充分了解产品再动手
