---
name: cardinal-instagram
description: Unless another style is requested, render a 3:4 Cardinal Instagram sale post from a supplied graded card photo and verified USD sale using the bundled offline renderer.
metadata:
  internal: true
---

# Cardinal Instagram · Big sale

Cardinal is One Lab’s market data platform for trading card collectors.
Use this skill to turn a real graded card photo and a verified completed
USD sale into a 1080 × 1440 Instagram graphic and caption. Choose from
three layouts. Explicit style requests take priority over this template.
Use `cardinal-twitter` for cream, `cardinal-ui-light` for light UI and
`cardinal-design-system` for custom dark UI. For tips or announcements, use `cardinal-design-system`.

Use the adjacent [sale.html](sale.html) without redesigning it. When reading this file via raw GitHub, replace SKILL.md with sale.html at the same revision and download the complete file. It contains the logo, subset of Geist with its license, palette and layouts. No network or login is needed to run it.

1. Obtain the actual slab photo and a confirmed completed sale. Match the printing, grade and visible certification number to the source. Ask for missing information. Never substitute reference prices, listings or bids for a sale. Prefer the final price including buyer premium and identify the basis in the caption. USD only.
2. Use a front-facing slab on white or transparent background with no other objects. Preserve the entire label and case. Never regenerate the card. Keep photos and outputs local.
3. Open sale.html in Chromium. Choose the photo, enter card name, year and set, grade, venue and USD amount. For layout A, enter the verified lot closing date and time with its time zone in #closed (e.g. Dec 17, 2026 · 12:50 AM ET). Use the actual lot close, never the last bid or the auction-wide end time. Use date only if time is unknown. Default to A (Spotlight). B (Sale ticket) uses an app panel. C (Price first) leads with the amount. For options export all three.
4. Save PNG using the built-in button. Verify 1080 × 1440, legibility, price, grade, intact borders and no clipped text. If needed, shorten the descriptive set name without changing the identity.
5. Return the PNG and a short collector-facing caption with the sale date and source link when available. Never invent details or publish automatically.

For automation use Python with Playwright and Chromium installed. Run this from the downloaded folder with the actual sale fields substituted.

```python
from pathlib import Path
from playwright.sync_api import sync_playwright

def export(photo, card, series, grade, venue, amount, layout="A", closed=""):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(Path("sale.html").resolve().as_uri())
        page.evaluate("document.fonts.ready")
        page.set_input_files("#photo", str(photo))
        for key in ("card", "series", "grade", "venue", "amount"):
            page.fill("#"+key, str(locals()[key]))
        page.fill("#closed", closed)
        page.select_option("#layout", index="ABC".index(layout))
        with page.expect_download() as event:
            page.click("#save", timeout=5000)
        event.value.save_as("Cardinal-"+layout+".png")
        browser.close()
```

If rendering is unavailable, give the user the matching sale.html download and exact fields to enter. Do not approximate the template through image generation.
