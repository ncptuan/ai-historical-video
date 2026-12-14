#!/usr/bin/env python3
"""Render a one-narrator Vietnamese script to one mp3 via ElevenLabs Text to Speech.

Adapted from the Narron podcast renderer (render_dialogue.py): same .env /
voices.json / chunk / stitch layout, but one voice and the plain TTS endpoint.

Script format: plain text. Paragraphs are separated by a blank line and are never
split mid-paragraph. Lines starting with '#' are ignored.

Usage:
    cp .env.example .env              # put ELEVENLABS_API_KEY in .env
    cp voices.example.json voices.json
    python3 render_voice.py path/to/script.vi.txt [--out path/to/voice.mp3]
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

API = "https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
HERE = Path(__file__).resolve().parent
CHAR_LIMIT = 4000
SPEECH_FILTER = "volume=3dB,alimiter=limit=0.95:attack=5:release=50:level=disabled"


def load_env(path: Path) -> None:
    if not path.exists():
        return
    for raw in path.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


SPEAKER_RE = re.compile(r"^\s*Narrator\s*:\s*", re.IGNORECASE)
TAG_RE = re.compile(r"\[[^\]\n]{1,40}\]\s*")


def clean_line(line: str, keep_tags: bool) -> str:
    """Drop the 'Narrator:' label; drop [serious]-style tags unless the model reads them (v3)."""
    line = SPEAKER_RE.sub("", line)
    if not keep_tags:
        line = TAG_RE.sub("", line)
    return line.strip()


def parse_paragraphs(text: str, keep_tags: bool = False) -> list[str]:
    paras, buf = [], []
    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith("#"):
            continue
        line = clean_line(line, keep_tags)
        if line:
            buf.append(line)
        elif buf:
            paras.append(" ".join(buf))
            buf = []
    if buf:
        paras.append(" ".join(buf))
    if not paras:
        raise SystemExit("Script is empty.")
    return paras


def chunk(paras: list[str]) -> list[str]:
    chunks, cur = [], ""
    for p in paras:
        if len(p) > CHAR_LIMIT:
            raise SystemExit(f"A paragraph is longer than {CHAR_LIMIT} characters. Split it: {p[:60]}...")
        if cur and len(cur) + len(p) + 1 > CHAR_LIMIT:
            chunks.append(cur)
            cur = ""
        cur = f"{cur} {p}".strip()
    if cur:
        chunks.append(cur)
    return chunks


def render(api_key: str, voice_id: str, text: str, model: str, prev_ids: list[str], next_text: str | None) -> tuple[bytes, str | None]:
    body: dict = {"text": text, "model_id": model}
    if prev_ids:
        body["previous_request_ids"] = prev_ids[-3:]
    req = urllib.request.Request(
        API.format(voice_id=voice_id),
        data=json.dumps(body).encode(),
        headers={"xi-api-key": api_key, "Content-Type": "application/json", "Accept": "audio/mpeg"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            return resp.read(), resp.headers.get("request-id")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise SystemExit(f"ElevenLabs {exc.code}: {detail}") from exc


def stitch(parts: list[Path], out: Path) -> None:
    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg:
        listing = out.with_suffix(".txt")
        listing.write_text("".join(f"file '{p.resolve()}'\n" for p in parts))
        subprocess.run(
            [ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", str(listing),
             "-af", SPEECH_FILTER, "-c:a", "libmp3lame", "-b:a", "128k", str(out)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        listing.unlink(missing_ok=True)
        return
    out.write_bytes(b"".join(p.read_bytes() for p in parts))
    print("ffmpeg not found; parts joined by appending mp3 bytes (no loudness filter).", file=sys.stderr)


def main() -> None:
    ap = argparse.ArgumentParser(description="Render a narrator script to one mp3.")
    ap.add_argument("script", type=Path)
    ap.add_argument("--voices", type=Path, default=HERE / "voices.json")
    ap.add_argument("--voice", default="narrator", help="key in voices.json")
    ap.add_argument("--out", type=Path, default=None, help="default: out/<script name>.mp3 beside this script")
    ap.add_argument("--model", default="eleven_multilingual_v2")
    args = ap.parse_args()

    load_env(HERE / ".env")
    api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not api_key:
        raise SystemExit(f"Set ELEVENLABS_API_KEY in {HERE / '.env'}")
    if not args.voices.exists():
        raise SystemExit(f"Missing {args.voices}. Copy voices.example.json to voices.json and paste the voice ID.")
    voice_id = str(json.loads(args.voices.read_text()).get(args.voice, "")).strip()
    if not voice_id or "PASTE_" in voice_id:
        raise SystemExit(f"Paste a real voice ID for '{args.voice}' in {args.voices}")

    chunks = chunk(parse_paragraphs(args.script.read_text(), keep_tags="v3" in args.model))
    out = args.out or (HERE / "out" / f"{args.script.stem}.mp3")
    part_dir = out.parent / f"{out.stem}-parts"
    part_dir.mkdir(parents=True, exist_ok=True)

    parts, ids = [], []
    for i, text in enumerate(chunks, 1):
        audio, rid = render(api_key, voice_id, text, args.model, ids, None)
        if rid:
            ids.append(rid)
        part = part_dir / f"part_{i:02d}.mp3"
        part.write_bytes(audio)
        parts.append(part)
        print(f"{part.name}: {len(text)} chars")
    stitch(parts, out)
    print(out)


if __name__ == "__main__":
    main()
