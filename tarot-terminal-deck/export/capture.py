"""
capture.py — Screenshot each slide of the HTML presentation using Playwright.

Usage:
    python export/capture.py

Output:
    export/slides/slide_01.png through slide_12.png
"""

from playwright.sync_api import sync_playwright
import time
import sys
from pathlib import Path

SLIDES_DIR = Path(__file__).parent / "slides"
HTML_FILE = Path(__file__).parent.parent / "index.html"
NUM_SLIDES = 12
WAIT_SECONDS = 1.5
WIDTH = 1920
HEIGHT = 1080
DEVICE_SCALE_FACTOR = 2


def build_file_url(path: Path) -> str:
    """Convert a Windows/POSIX path to a file:/// URL with forward slashes."""
    resolved = path.resolve()
    # On Windows, Path.as_posix() gives e.g. G:/foo/bar — prepend file:///
    posix = resolved.as_posix()
    if not posix.startswith("/"):
        # Windows absolute path like G:/...
        return f"file:///{posix}"
    return f"file://{posix}"


def main() -> None:
    # Validate source file exists
    if not HTML_FILE.exists():
        print(f"ERROR: HTML file not found: {HTML_FILE}", file=sys.stderr)
        sys.exit(1)

    # Ensure output directory exists
    SLIDES_DIR.mkdir(parents=True, exist_ok=True)

    url = build_file_url(HTML_FILE)
    print(f"Source URL : {url}")
    print(f"Output dir : {SLIDES_DIR}")
    print(f"Resolution : {WIDTH}×{HEIGHT} @ {DEVICE_SCALE_FACTOR}x (retina)\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        try:
            context = browser.new_context(
                viewport={"width": WIDTH, "height": HEIGHT},
                device_scale_factor=DEVICE_SCALE_FACTOR,
            )
            page = context.new_page()

            # Navigate to the presentation
            page.goto(url, wait_until="networkidle", timeout=30_000)

            # Give any entrance animations a moment to stabilise
            time.sleep(WAIT_SECONDS)

            for slide_num in range(1, NUM_SLIDES + 1):
                filename = f"slide_{slide_num:02d}.png"
                output_path = SLIDES_DIR / filename

                # Slide 1 is already visible on load; advance for subsequent slides
                if slide_num > 1:
                    page.keyboard.press("ArrowRight")
                    time.sleep(WAIT_SECONDS)

                page.screenshot(path=str(output_path), full_page=False)
                print(f"[{slide_num}/{NUM_SLIDES}] Captured {filename}")

        except Exception as exc:
            print(f"\nERROR during capture: {exc}", file=sys.stderr)
            sys.exit(1)
        finally:
            browser.close()

    print(f"\nDone — {NUM_SLIDES} slides saved to: {SLIDES_DIR}")


if __name__ == "__main__":
    main()
