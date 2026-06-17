"""
build_pptx.py — Assemble slide screenshots into a PPTX presentation.

Usage:
    python export/build_pptx.py

Input:
    export/slides/slide_01.png through slide_12.png

Output:
    AI占卜师_路演PPT.pptx  (in the project root)
"""

import sys
from pathlib import Path

from pptx import Presentation
from pptx.util import Cm
from pptx.enum.text import PP_ALIGN

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
SLIDES_DIR = Path(__file__).parent / "slides"
OUTPUT_PATH = Path(__file__).parent.parent / "AI占卜师_路演PPT.pptx"
NUM_SLIDES = 12

# ---------------------------------------------------------------------------
# Slide dimensions — 33.87 cm × 19.05 cm (standard 16:9 widescreen)
# ---------------------------------------------------------------------------
SLIDE_WIDTH = Cm(33.87)
SLIDE_HEIGHT = Cm(19.05)

# ---------------------------------------------------------------------------
# Speaker notes (one entry per slide, 1-indexed)
# ---------------------------------------------------------------------------
SPEAKER_NOTES = [
    "",  # placeholder so index 1 == slide 1
    "开场：90天从宿舍到产品，AI占卜师是我自己的需求——一个帮我在深夜想清楚的工具。",
    "痛点：不是说用户迷信，而是现有工具都解决不了'如何结构化地思考'这个需求。",
    "洞察：塔罗牌的魔力不在神秘，而在仪式感降低了认知防御，让人愿意诚实面对自己。",
    "产品：演示6步流程，重点讲抽牌仪式的沉浸感和AI解读的多视角深度。",
    "功能：强调离线PWA和零框架——这不是技术炫技，是用户体验决策。",
    "技术：¥30/月的基础设施成本是护城河——竞品的百分之一，但体验更好。",
    "市场：身心健康是10年赛道，但AI+仪式化UX的切入点是蓝海，没有直接竞争者。",
    "商业：免费用户是口碑引擎，¥25/月是情感投资而非工具订阅，用户愿意为'意义'付费。",
    "牵引力：90天冷启动，67%的Day-7留存证明产品有黏性，不是一次性尝鲜。",
    "路线图：Q3已完成核心，Q4社区化，2026年全球化——每步都有清晰的里程碑。",
    "团队：一个人，两个已上线产品，证明执行力。寻找的是补充，不是替代。",
    "行动号召：扫码体验，感受一次仪式。投资的不是一个App，是下一代自我认知工具。",
]


def add_slide_with_image(prs: Presentation, image_path: Path, notes_text: str) -> None:
    """Append a blank slide, fill it with image, and set speaker notes."""
    blank_layout = prs.slide_layouts[6]  # layout index 6 = "Blank"
    slide = prs.slides.add_slide(blank_layout)

    # Insert image stretched to fill the entire slide
    slide.shapes.add_picture(
        str(image_path),
        left=0,
        top=0,
        width=SLIDE_WIDTH,
        height=SLIDE_HEIGHT,
    )

    # Set speaker notes
    if notes_text:
        notes_frame = slide.notes_slide.notes_text_frame
        notes_frame.text = notes_text
        # Ensure the paragraph alignment is left (default) — just being explicit
        for para in notes_frame.paragraphs:
            para.alignment = PP_ALIGN.LEFT


def main() -> None:
    # Verify all slide images exist before starting
    missing = []
    for n in range(1, NUM_SLIDES + 1):
        img = SLIDES_DIR / f"slide_{n:02d}.png"
        if not img.exists():
            missing.append(str(img))

    if missing:
        print("ERROR: The following slide images are missing:", file=sys.stderr)
        for m in missing:
            print(f"  {m}", file=sys.stderr)
        print(
            "\nRun  python export/capture.py  first to generate screenshots.",
            file=sys.stderr,
        )
        sys.exit(1)

    # Build presentation
    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT

    print(f"Assembling {NUM_SLIDES} slides …")
    for n in range(1, NUM_SLIDES + 1):
        image_path = SLIDES_DIR / f"slide_{n:02d}.png"
        notes_text = SPEAKER_NOTES[n]
        add_slide_with_image(prs, image_path, notes_text)
        print(f"  [{n}/{NUM_SLIDES}] {image_path.name}")

    try:
        prs.save(str(OUTPUT_PATH))
    except OSError as exc:
        print(f"\nERROR: Could not save PPTX — {exc}", file=sys.stderr)
        sys.exit(1)

    print(f"\nPPTX saved: {OUTPUT_PATH.name}")
    print(f"Full path : {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
