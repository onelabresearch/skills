---
name: tiktok-remix
description: Clean TikTok screen recordings or downloaded clips and stitch selected moments into one full-screen vertical MP4. Use for TikTok remixes, pack openings, reaction compilations, UI cleanup, and Cardinal reveal edits.
metadata:
  internal: true
---

# TikTok remix

Make the edit. Handle shot selection, crop coordinates, rendering and review yourself. Default to one clean video with original sound and creator credit. Keep source media and edit lists private.

## 1. Find the moments

Use supplied clips or accessible authorized originals. For links, prefer the original file or a clean player view with controls hidden. If only a blocked link is available, request the source upload. Keep a local mapping of each clip to its creator and URL.

Inspect the real frames. This example samples the first 12 seconds. Change the seek time to cover the source, then inspect promising sections at 6–10 fps.

```sh
ffprobe -v error -show_streams -show_format -of json input.mp4
ffmpeg -v error -ss 0 -i input.mp4 -vf "fps=2,scale=180:-2,tile=6x4" -frames:v 1 sheet.jpg
```

Respect requested order. Otherwise open on a strong moment, keep enough lead-in to understand the reveal, hold the reaction and cut on action. Keep each reaction paired with its actual reveal. Skip dead air, swipes, unrelated turns, promos, repeated loops and app outros. Preserve speech through the end of the phrase. Use hard cuts at natural pauses.

## 2. Frame each shot

Measure in upright source pixels. Check the first, middle and last frames, every overlay change and the furthest movement of the subject.

- Mark the status bar, action buttons, captions from the app, navigation, progress bar and any stale price labels. Keep meaningful subtitles, faces, hands and card details.
- Fit the largest clean 9:16 window. For a clear rectangle W by H, take k = floor(min(W/18, H/32)). Use width 18k and height 32k. Pick even top-left coordinates inside it. Shift toward the subject. Never stretch the footage.
- When the card moves left, shift the window left with it. Use a fixed crop when possible. For a direction change, split the shot and start the next crop at the previous endpoint. Check for jumps.
- If an old price flashes for two frames, trim those frames or move that shot's crop. If controls cover the subject, recover a clean source or select a different moment. Flag any unavoidable conflict. Avoid blur bars, fake detail and split screens.
- Preserve creator attribution. If the crop loses the handle, set `credit` to the verified creator on every affected cut. Never guess a handle.

## 3. Render

Use Python 3.9+ and FFmpeg with ffprobe, libx264, AAC and drawtext for credits. Save a local `cuts.json` array in playback order. Paths resolve beside the JSON. Times are source seconds, out exclusive. Crop is [left, top, width, height]. Optional `to` is the final [left, top] for a linear pan. Replace these illustrative values for each source.

```json
[
  {"file":"a.mp4","in":1.2,"out":3.6,"crop":[72,192,360,640],"to":[8,192],"credit":"@creator_a"},
  {"file":"b.mp4","in":8.1,"out":11.4,"crop":[108,160,810,1440],"credit":"@creator_b"}
]
```

Run from the installed skill folder with absolute paths to the private job directory. Use fresh output names.

```sh
python3 scripts/remix.py "$JOB/cuts.json" "$JOB/draft.mp4" --preview
python3 scripts/remix.py "$JOB/cuts.json" "$JOB/remix.mp4"
```

Review the 360×640 draft before the second command. The renderer reads originals for both passes, prints cut times, fills silent clips with silence and checks duration and frame count. Final output is 1080×1920, 30 fps, H.264 yuv420p and 48 kHz stereo AAC. Upscaling cannot restore missing detail.

## 4. Review and deliver

Inspect both sides of every printed cut and the whole reveal at phone size. Check all four edges for leftover UI, clipped text, partial cards and moving marks. Check credit contrast against the footage and clearance from the destination controls. Listen for clipped words, clicks, sync drift and abrupt volume changes. Correct the cut list and render again if needed.

Only add Cardinal graphics when requested. Keep video full-screen, logo small at upper left, verified prices timed to reveals and creator credit with onelab.im/cardinal low over the footage. Reserve gold accents for the standout pull. Keep the clean version free of added marketing.

Deliver the reviewed MP4 with duration and source credits. This is an uploadable edit. Native TikTok Stitch attribution requires the in-app workflow. Do not claim a native link or publish without a request.
