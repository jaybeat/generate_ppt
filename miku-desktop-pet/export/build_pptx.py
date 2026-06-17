"""
python-pptx 组装脚本 — miku-desktop-pet
将 export/slides/slide_01~12.png 组装成 16:9 PPTX 文件
"""

from pathlib import Path
from pptx import Presentation
from pptx.util import Cm

SLIDES_DIR = Path("G:/multi-agents/miku-desktop-pet/export/slides")
OUTPUT_PATH = Path("G:/multi-agents/miku-desktop-pet/Miku-AI桌面宠物路演.pptx")
TOTAL_SLIDES = 12


def main():
    prs = Presentation()

    # 16:9 尺寸
    prs.slide_width = Cm(33.87)
    prs.slide_height = Cm(19.05)

    # 空白布局（index=6）
    blank_layout = prs.slide_layouts[6]

    for i in range(1, TOTAL_SLIDES + 1):
        img_path = SLIDES_DIR / f"slide_{i:02d}.png"
        if not img_path.exists():
            print(f"  警告：找不到 {img_path}，跳过")
            continue

        slide = prs.slides.add_slide(blank_layout)

        # 图片从 (0,0) 铺满整张幻灯片
        slide.shapes.add_picture(
            str(img_path),
            left=0,
            top=0,
            width=prs.slide_width,
            height=prs.slide_height,
        )
        print(f"  添加幻灯片 {i:02d}/{TOTAL_SLIDES}")

    prs.save(str(OUTPUT_PATH))
    print(f"\n完成！PPTX 已保存至：{OUTPUT_PATH}")


if __name__ == "__main__":
    main()
