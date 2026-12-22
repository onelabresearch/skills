---
name: cardinal-ui-light
description: Create Cardinal UI light mode graphics when explicitly requested, including light UI Instagram comparisons and X posts with a pale dot grid and white panels.
metadata:
  internal: true
---

# Cardinal UI light mode

Use this style only by request. Cream Twitter graphics use `cardinal-twitter`.
Dark UI uses `cardinal-design-system`. Keep the requested aspect ratio.
For other subjects, adapt the panels to verified charts, rankings or real
product photos. Remove every example label, source and glyph that no longer
applies. Preserve the original card art and grade. Label estimates and keep
reference prices distinct from completed sales.

[Editable SVG template](comparison.svg)

![Estimated Charizard pull odds per English pack. Base Set is 1 in 45 and Scarlet & Violet 151 is 1 in 225.](comparison.svg)

## Layout

- Use a 1080 × 1440 canvas with 64 px side margins. Place the mark and Cardinal at upper left and the comparison period at upper right.
- Lead with one short question across two lines. Give the unit and any estimate qualifier directly below.
- Stack two white panels with square corners, a 2 px border and 30 px gap. Allow 40 px of horizontal padding. Left-align the year, set and card. Right-align the main figure.
- Use blue for the second series only. Keep both labels legible without color. Omit gradients, shadows and decorative controls.
- Put assumptions and attribution below the panels. Finish with a thin rule and onelab.im/cardinal.

## Tokens

| Role | Value |
| --- | --- |
| Canvas / dots | #F8F9FB / #D5D8DF, radius 1.35 px every 24 px |
| Panel / border / footer rule | #FFFFFF / #CBD0D8 / #BAC0CA |
| Ink / secondary / accent | #16181B / #60646B / #204FEB |
| Headline / figure | Inter 102 px 550 / 84 px 560, tracking −0.065 em |
| Subtitle / set / card / sources | Inter 35 / 41 / 31 / 26 px |
| Period / year / URL | DM Mono 26 / 25 / 26 px |

## Reuse

Copy the SVG and edit its title, labels, figures and sources. Verify the data for each new post. The example uses one pack per glyph and 45 glyphs per row. Each use of #row adds 45 packs. For other counts, redraw the rows with an exact remainder or replace the plot with a proportional bar on a shared scale. Adjust panel heights and subsequent positions together.

Install Inter and DM Mono for matching metrics. Render at 2160 × 2880 and downsample to 1080 × 1440. Check the exported PNG at phone width for clipped text, figure alignment and correct counts.


Return a PNG and concise alt text for review. Leave publishing to the user.
