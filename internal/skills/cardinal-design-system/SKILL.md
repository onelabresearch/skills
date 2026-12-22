---
name: cardinal-design-system
description: Create Cardinal dark UI graphics with a dark dotted canvas. Default for Instagram editorial posts, tips, launches and carousels. Use for X only when dark UI is requested.
metadata:
  internal: true
---

# Cardinal dark UI graphics

Cardinal is One Lab’s market data platform for trading card collectors.
Use this skill to turn a tip, announcement or verified observation into
a branded PNG for X or Instagram. The template, colors and logo are bundled.
Download the complete skill folder, including `assets/` and `scripts/`.
You can create graphics without access to Cardinal’s app repository.

Use the requested style even when the platform differs. For cream Twitter/X
graphics use `cardinal-twitter`. For UI light mode use `cardinal-ui-light`.
For captions, pair this with `cardinal-brand`. For a standard Instagram sale with a
graded card photo, use `cardinal-instagram`.

Choose one collector question, product action or verified observation per image.
Draft a short headline, a supporting line, a section label and a footer.
Use the footer for context such as a source and as-of date. Distinguish
reference closes from completed sales. Put the full link in the caption.

## Render a text graphic

Run from this skill folder. The first command sets up Chromium if missing.

```sh
uv run --with playwright playwright install chromium --only-shell
uv run scripts/post.py --label 'Collector tip' --title 'Check the edition first.' \
  --detail 'Match the set, card number and printing before comparing grades.' \
  --footer 'Card identification' tip.png
```

Default output is 1200 × 675. Add `--portrait` for 1080 × 1440 and render
one file per slide for a carousel. Shorten copy if it overflows. With an
existing Playwright environment, use `python scripts/post.py` directly.

## Compose a custom image

Read [cardinal.css](assets/cardinal.css) for the actual values and use
[post.html](assets/post.html) as a layout example. Keep the dark dot grid,
square surfaces, thin rules, sans headline and spaced mono labels. Scale
type to the canvas. Use primary for emphasis and reserve positive and
negative for verified directional changes. Include a sign or text label.

For generated art, describe the subject, light and crop. Request a text-free
background with space for the headline. Composite the supplied photo, exact
[mark](assets/mark.svg), type and any verified figures afterward. Preserve
card artwork, labels and cases. Never generate evidence, UI screenshots or
price paths. For a standard sale Instagram graphic use the dedicated sale
renderer with the real slab photo.

Inspect the PNG at phone size for clipping, contrast and accurate details.
Return the image, concise alt text and a collector-facing caption for review.
Keep drafts local and leave publishing to the user.
