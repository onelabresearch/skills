# /// script
# dependencies = ["playwright"]
# ///
"""Render a local editorial graphic with the bundled Cardinal assets."""
import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright

parser = argparse.ArgumentParser(description=__doc__)
fields = ("label", "title", "detail", "footer")
for key in fields:
    parser.add_argument("--" + key, required=True)
parser.add_argument("--portrait", action="store_true")
parser.add_argument("output", type=Path)
args = parser.parse_args()
if args.output.suffix.lower() != ".png" or args.output.exists():
    parser.error("Choose an unused .png path")
if any(not getattr(args, key).strip() for key in fields):
    parser.error("All fields need visible text")

template = Path(__file__).resolve().parents[1] / "assets/post.html"
width, height = (1080, 1440) if args.portrait else (1200, 675)
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": width, "height": height}, offline=True)
    page.goto(template.as_uri())
    for key in fields:
        page.locator("#" + key).evaluate("(el, text) => el.textContent = text", getattr(args, key))
    page.evaluate("document.fonts.ready")
    if not page.evaluate("""() => document.images[0].naturalWidth &&
        getComputedStyle(document.body).getPropertyValue('--fg').trim()"""):
        parser.error("Check the bundled mark and stylesheet")
    if page.evaluate("""() => document.documentElement.scrollWidth > innerWidth ||
        document.documentElement.scrollHeight > innerHeight ||
        document.querySelector('footer').getBoundingClientRect().bottom >
          innerHeight - parseFloat(getComputedStyle(document.body).paddingBottom) + 1"""):
        parser.error("Shorten the copy to fit this layout")
    page.screenshot(path=args.output)
    browser.close()
