"""Render local, square-pixel clips in edit-list order. Python 3.9+, FFmpeg."""
import argparse
import json
import re
import subprocess
from pathlib import Path


def probe(path):
    return json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)
    ]))


def frame_size(stream):
    angle = next((s["rotation"] for s in stream.get("side_data_list", [])
                  if "rotation" in s), stream.get("tags", {}).get("rotate", 0))
    size = stream["width"], stream["height"]
    return size[::-1] if int(angle) % 180 else size


def render(plan, output, preview):
    width = 360 if preview else 1080
    clips = json.loads(plan.read_text(encoding="utf-8"))
    if not clips or not isinstance(clips, list):
        raise ValueError("Expected a nonempty list of cuts")
    inputs, graph, pairs, cache = [], [], [], {}
    total = 0
    for i, cut in enumerate(clips):
        path = (plan.parent / cut["file"]).resolve(strict=True)
        if path not in cache:
            cache[path] = probe(path)
        info = cache[path]
        streams = info["streams"]
        video = next(s for s in streams if s["codec_type"] == "video")
        w, h = frame_size(video)
        if video.get("sample_aspect_ratio") not in (None, "1:1", "0:1", "N/A"):
            raise ValueError("Normalize non-square pixels before measuring")
        start, end = float(cut["in"]), float(cut["out"])
        frames = round((end - start) * 30)
        if not 0 <= start < end <= float(video.get("duration", info["format"]["duration"])) or frames < 2:
            raise ValueError(f"Cut {i+1}: invalid times")
        seconds = frames / 30
        x, y, cw, ch = cut["crop"]
        ex, ey = cut.get("to", [x, y])
        if (not all(type(v) is int and v >= 0 and v % 2 == 0 for v in (x,y,cw,ch,ex,ey))
                or not cw or cw*16 != ch*9 or max(x,ex)+cw > w or max(y,ey)+ch > h):
            raise ValueError(f"Cut {i+1}: need even 9:16 crop inside {w}x{h}")
        print(f"{total/30:.3f}s  {path.name}  {start}–{end}  {w}x{h}", flush=True)
        total += frames
        inputs.extend(["-threads", "2", "-ss", str(start), "-t", str(end-start), "-i", str(path)])
        motion = f"{x}+({ex-x})*n/{frames-1}:{y}+({ey-y})*n/{frames-1}"
        vf = (f"[{i}:v:0]fps=30:start_time=0,tpad=stop_mode=clone:stop_duration=0.1,"
              f"trim=end_frame={frames},setpts=PTS-STARTPTS,crop={cw}:{ch}:{motion},"
              f"scale={width}:{width*16//9}:flags=lanczos,setsar=1,format=yuv420p")
        credit = cut.get("credit")
        if credit:
            if not re.fullmatch(r"@[A-Za-z0-9_.]{1,30}", credit):
                raise ValueError("Use a verified @handle for credit")
            vf += (f",drawtext=text={credit}:fontsize={width//32}:fontcolor=white:"
                   f"borderw={width//360}:bordercolor=black@0.7:x=w*0.05:y=h*0.79")
        graph.append(vf + f"[v{i}]")
        audio = (f"[{i}:a:0]aresample=48000:async=1:first_pts=0"
                 if any(s["codec_type"] == "audio" for s in streams)
                 else "anullsrc=r=48000:cl=stereo")
        graph.append(f"{audio},aformat=sample_fmts=fltp:channel_layouts=stereo,"
                     f"apad,atrim=end_sample={frames*1600},asetpts=PTS-STARTPTS,"
                     f"afade=t=in:d=0.005,afade=t=out:st={seconds-0.005}:d=0.005[a{i}]")
        pairs.append(f"[v{i}][a{i}]")
    graph.append("".join(pairs) + f"concat=n={len(clips)}:v=1:a=1[v][a]")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-n", *inputs,
                    "-filter_complex_threads", "3", "-filter_complex", ";".join(graph),
                    "-map", "[v]", "-map", "[a]", "-map_metadata", "-1", "-map_chapters", "-1",
                    "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-threads", "4",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(output)], check=True)
    v, a = probe(output)["streams"]
    if (int(v["nb_frames"]) != total or abs(float(a["duration"])-total/30) > 1/30
            or v["avg_frame_rate"] != "30/1" or abs(float(v["duration"])-total/30) > 0.001
            or frame_size(v) != (width, width*16//9)):
        raise RuntimeError("Check output timing or size before delivery")
    print(f"{output} • {total} frames • {total/30:.3f}s")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--preview", action="store_true")
    args = parser.parse_args()
    render(args.plan, args.output, args.preview)
