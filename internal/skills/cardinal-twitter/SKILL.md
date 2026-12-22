---
name: cardinal-twitter
description: Create Cardinal Twitter or X graphics, tweet charts, rankings and sale recaps in the minimal cream editorial style. Use for cream graphics on any platform and by default for X unless a UI style is requested.
metadata:
  internal: true
---

# Cardinal Twitter graphics

Use one verified finding per image. Explicit dark UI requests use
`cardinal-design-system`. Explicit UI light mode uses `cardinal-ui-light`.

## Layout

Start from [ranking.svg](ranking.svg). Its numbers are illustrative.
Replace all sample content including the accessible title and description.

- Default to 1200 × 1200 with 60 px margins. Export at 2400 × 2400.
  Adapt to a requested aspect ratio while preserving the same hierarchy.
- Flat cream #F8F5EC, ink #171714, muted #706D63, rules and tracks #E5E1D6.
  Keep the canvas bare. Omit dot grids, panels, badges, gradients and shadows.
- Set the subject at top left and a compact mono date or period at right.
  Below a thin rule, lead with one large number and a short explanation.
  Use a regular sans such as Inter or Geist and mono for small labels.
- Align values to the right. For ranked items, sort descending and scale
  bar widths from zero using the largest value as the full track.
  With real thumbnails, reserve 170 px at left and shorten all tracks
  together. Contain each image without distorting the product or grade.
- For time series, replace the rows with a single plot. Keep dates sparse,
  label units, show negative bars below zero and hatch projected periods.
- Finish with a thin rule, small Cardinal mark at left and onelab.im/cardinal
  at right. Keep longer attribution in the caption.

Verify totals, dates, units and grading details. Distinguish completed sales
from asking prices and estimates. Never invent missing data or product photos.
Export the edited copy with `inkscape post.svg -w 2400 -o post.png` or an
equivalent SVG renderer. Check phone-size legibility, bar lengths and clipping.
Return the PNG, alt text and a short sourced caption for review. Leave posting
to the user.
