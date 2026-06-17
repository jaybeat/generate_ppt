"""
Generate PPTX from HTML slideshow using Playwright screenshots.
"""
import asyncio
import time
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Emu
from pptx.dml.color import RGBColor
from lxml import etree
import subprocess
import sys

SLIDE_COUNT = 10
HTML_PATH = Path(r"G:\multi-agents\docs\路演ppt.html")
SLIDES_DIR = Path(r"G:\multi-agents\docs\slides")
OUTPUT_PPTX = Path(r"G:\multi-agents\docs\路演PPT.pptx")

SLIDES_DIR.mkdir(parents=True, exist_ok=True)


async def take_screenshots():
    from playwright.async_api import async_playwright

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page(viewport={"width": 1920, "height": 1080})

        file_uri = HTML_PATH.as_uri()
        print(f"Opening: {file_uri}")
        await page.goto(file_uri, wait_until="networkidle")
        await page.wait_for_timeout(3000)

        # Inject CSS
        css = """
        .anim-item { opacity:1!important; transform:none!important; transition:none!important; }
        .nav-dots, #navDots, .progress-bar, #progressBar, .page-counter, #pageCounter { display:none!important; }
        #particles, .ambient-orb { display:none!important; }
        *, *::before, *::after { animation-play-state: paused!important; }
        html { scroll-behavior: auto!important; }
        """
        await page.add_style_tag(content=css)

        # Inject JS
        await page.evaluate("""
            document.querySelectorAll('.anim-item').forEach(el => el.classList.add('visible'));
            document.querySelectorAll('[data-count]').forEach(el => { el.textContent = el.dataset.count; });
            document.querySelectorAll('.bar-fill').forEach(el => { if(el.dataset.height) el.style.width = el.dataset.height + '%'; });
        """)

        for i in range(SLIDE_COUNT):
            slide_id = f"slide-{i}"
            out_path = SLIDES_DIR / f"slide-{i:02d}.png"

            # Scroll slide into view
            await page.evaluate(f"""
                const el = document.getElementById('{slide_id}');
                if (el) {{
                    el.scrollIntoView({{behavior: 'instant', block: 'start'}});
                }}
            """)
            await page.wait_for_timeout(800)

            await page.screenshot(path=str(out_path), full_page=False)
            print(f"  Captured slide {i}: {out_path.name}")

        await browser.close()
        print("Screenshots done.")


TRANSITIONS = [
    ("fade",  None),
    ("push",  "l"),
    ("wipe",  "l"),
    ("fade",  None),
    ("push",  "r"),
    ("wipe",  "r"),
    ("fade",  None),
    ("push",  "u"),
    ("wipe",  "d"),
    ("fade",  None),
]

PPTX_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
DRAWINGML_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"


def add_transition(slide, trans_type, direction):
    """Insert p:transition XML element into slide XML."""
    spTree = slide.shapes._spTree
    slide_el = spTree.getparent()

    # Build transition element
    nsmap = {"p": PPTX_NS, "a": DRAWINGML_NS}

    trans_el = etree.SubElement(slide_el, f"{{{PPTX_NS}}}transition")
    trans_el.set("spd", "med")
    trans_el.set("advTm", "0")

    if trans_type == "fade":
        fade_el = etree.SubElement(trans_el, f"{{{PPTX_NS}}}fade")
    elif trans_type == "push":
        push_el = etree.SubElement(trans_el, f"{{{PPTX_NS}}}push")
        if direction:
            push_el.set("dir", direction)
    elif trans_type == "wipe":
        wipe_el = etree.SubElement(trans_el, f"{{{PPTX_NS}}}wipe")
        if direction:
            wipe_el.set("dir", direction)


def build_pptx():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    blank_layout = prs.slide_layouts[6]  # Blank layout

    slide_width = prs.slide_width
    slide_height = prs.slide_height

    for i in range(SLIDE_COUNT):
        img_path = SLIDES_DIR / f"slide-{i:02d}.png"
        if not img_path.exists():
            print(f"  WARNING: {img_path} not found, skipping.")
            continue

        slide = prs.slides.add_slide(blank_layout)
        slide.shapes.add_picture(
            str(img_path),
            Emu(0), Emu(0),
            slide_width, slide_height
        )

        trans_type, direction = TRANSITIONS[i % len(TRANSITIONS)]
        add_transition(slide, trans_type, direction)

        print(f"  Added slide {i}: {img_path.name} (transition: {trans_type})")

    prs.save(str(OUTPUT_PPTX))
    size = OUTPUT_PPTX.stat().st_size
    print(f"\nSaved: {OUTPUT_PPTX}")
    print(f"File size: {size / 1024:.1f} KB ({size / 1024 / 1024:.2f} MB)")
    return prs.slides.__len__()


async def main():
    print("=== STEP 1: Playwright Screenshots ===")
    await take_screenshots()

    print("\n=== STEP 2: Building PPTX ===")
    count = build_pptx()
    print(f"\nDone! Generated {count} slides -> {OUTPUT_PPTX}")


if __name__ == "__main__":
    asyncio.run(main())
