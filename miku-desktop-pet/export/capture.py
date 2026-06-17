"""
Playwright 截图脚本 — miku-desktop-pet
截取 index.html 中全部 12 张幻灯片，保存为 PNG 到 export/slides/
"""

import time
from pathlib import Path
from playwright.sync_api import sync_playwright

HTML_PATH = Path("G:/multi-agents/miku-desktop-pet/index.html")
SLIDES_DIR = Path("G:/multi-agents/miku-desktop-pet/export/slides")
TOTAL_SLIDES = 12


def main():
    SLIDES_DIR.mkdir(parents=True, exist_ok=True)

    # Windows 路径转换：file:///G:/...
    url = "file:///" + HTML_PATH.as_posix()

    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(
            viewport={"width": 1920, "height": 1080},
            device_scale_factor=2,  # retina
        )
        page = context.new_page()
        page.goto(url)

        # 等待页面完全加载
        time.sleep(2)

        for i in range(1, TOTAL_SLIDES + 1):
            time.sleep(1.5)  # 等动画稳定
            out_path = str(SLIDES_DIR / f"slide_{i:02d}.png")
            page.screenshot(path=out_path)
            print(f"  截图 {i:02d}/{TOTAL_SLIDES}: {out_path}")

            if i < TOTAL_SLIDES:
                page.keyboard.press("ArrowRight")

        browser.close()

    print(f"\n完成！共 {TOTAL_SLIDES} 张截图，保存至：{SLIDES_DIR}")


if __name__ == "__main__":
    main()
