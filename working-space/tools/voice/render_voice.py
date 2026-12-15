#!/usr/bin/env python3
"""Render a one-narrator Vietnamese script to one mp3 via ElevenLabs Text to Speech.

Adapted from the Narron podcast renderer (render_dialogue.py): same .env /
voices.json / chunk / stitch layout, but one voice and the plain TTS endpoint.

Script format: plain text. Paragraphs are separated by a blank line and are never
split mid-paragraph. Lines starting with '#' are ignored.

Usage (add --engine edge for the free Edge voice; needs `pip install edge-tts` and ffmpeg):
    cp .env.example .env              # put ELEVENLABS_API_KEY in .env
    cp voices.example.json voices.json
    python3 render_voice.py path/to/script.vi.txt [--out path/to/voice.mp3]
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import re
import shutil
import subprocess
import sys
import time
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


def load_pronounce(path: Path) -> list[tuple[re.Pattern, str]]:
    """Respell foreign names the way a Vietnamese narrator says them (longest key first)."""
    if not path.exists():
        return []
    table = json.loads(path.read_text())
    keys = sorted(table, key=len, reverse=True)
    return [(re.compile(rf"(?<![\w-]){re.escape(k)}(?![\w-])"), table[k]) for k in keys]


def parse_paragraphs(text: str, keep_tags: bool = False, pronounce: list | None = None) -> list[str]:
    for pat, repl in pronounce or []:
        text = pat.sub(repl, text)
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


def render(api_key: str, voice_id: str, text: str, model: str, prev_ids: list[str], next_text: str | None, lang: str = "", settings: dict | None = None) -> tuple[bytes, str | None]:
    body: dict = {"text": text, "model_id": model}
    # multilingual_v2 has no language_code (it guesses from text); v3 / turbo / flash accept it.
    if settings:
        body["voice_settings"] = settings
    if lang and model != "eleven_multilingual_v2":
        body["language_code"] = lang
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


EDGE_VOICE = "vi-VN-HoaiMyNeural"
SENTENCE_RE = re.compile(r"(?<=[.?!…])\s+")


def split_sentences(paras: list[str]) -> list[str]:
    return [s for p in paras for s in SENTENCE_RE.split(p) if s.strip()]


def edge_render(text: str, voice: str, rate: str, timeout: float = 25, tries: int = 4) -> bytes:
    """One sentence through edge-tts. A long request can stall and silently drop its tail,
    so we send one sentence at a time, time it out, and retry."""
    try:
        import edge_tts
    except ImportError:
        raise SystemExit("edge-tts is not installed: pip install edge-tts")

    async def once() -> bytes:
        audio = b""
        async for msg in edge_tts.Communicate(text, voice, rate=rate).stream():
            if msg["type"] == "audio":
                audio += msg["data"]
        return audio

    last: Exception | None = None
    for attempt in range(1, tries + 1):
        try:
            audio = asyncio.run(asyncio.wait_for(once(), timeout))
            if audio:
                return audio
            last = RuntimeError("empty audio")
        except Exception as exc:  # network stall, 403, timeout
            last = exc
        time.sleep(2 * attempt)
    raise SystemExit(f"edge-tts failed after {tries} tries on: {text[:60]!r} ({last!r})")


def silence(path: Path, seconds: float) -> None:
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise SystemExit("ffmpeg is required for --engine edge (pauses between sentences).")
    subprocess.run(
        [ffmpeg, "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", str(seconds),
         "-c:a", "libmp3lame", "-b:a", "48k", str(path)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )


TRIM_FILTER = (
    "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,"
    "areverse,"
    "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,"
    "areverse"
)


def trim_silence(src: Path, dst: Path) -> None:
    """Edge pads every sentence with ~0.2 s of silence before and ~0.85 s after. Cut it,
    so --pause is the only gap between sentences."""
    subprocess.run(
        [shutil.which("ffmpeg") or "ffmpeg", "-y", "-i", str(src), "-af", TRIM_FILTER,
         "-c:a", "libmp3lame", "-b:a", "48k", str(dst)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )


def render_edge(args: argparse.Namespace) -> None:
    paras = parse_paragraphs(args.script.read_text(), keep_tags=False, pronounce=load_pronounce(args.pronounce))
    sentences = split_sentences(paras)
    out = args.out or (HERE / "out" / f"{args.script.stem}.mp3")
    part_dir = out.parent / f"{out.stem}-parts"
    part_dir.mkdir(parents=True, exist_ok=True)
    gap = part_dir / "gap.mp3"
    silence(gap, args.pause)

    parts = []
    for i, text in enumerate(sentences, 1):
        part = part_dir / f"s_{i:03d}.mp3"
        raw = part_dir / f"raw_{i:03d}.mp3"
        raw.write_bytes(edge_render(text, args.edge_voice, args.rate))
        trim_silence(raw, part)
        raw.unlink()
        parts += [part, gap]
        print(f"{part.name}: {len(text)} chars", flush=True)
    stitch(parts[:-1], out)
    print(f"{len(sentences)} sentences -> {out}")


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
    ap.add_argument("--lang", default="vi", help="ISO language code forced on the model (not used by eleven_multilingual_v2)")
    ap.add_argument("--pronounce", type=Path, default=HERE / "pronounce.json", help="name respelling table")
    ap.add_argument("--stability", type=float, default=None, help="default 0.75 (v3: 0.5)")
    ap.add_argument("--similarity", type=float, default=0.9)
    ap.add_argument("--style", type=float, default=0.0)
    ap.add_argument("--engine", choices=["elevenlabs", "edge"], default="elevenlabs",
                    help="edge = free Microsoft Edge TTS (unofficial endpoint; licence for commercial use unclear)")
    ap.add_argument("--edge-voice", default=EDGE_VOICE)
    ap.add_argument("--rate", default="+0%", help="edge speaking rate, e.g. -10%%")
    ap.add_argument("--pause", type=float, default=0.25, help="edge: seconds of silence between sentences")
    args = ap.parse_args()

    if args.engine == "edge":
        render_edge(args)
        return

    load_env(HERE / ".env")
    api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not api_key:
        raise SystemExit(f"Set ELEVENLABS_API_KEY in {HERE / '.env'}")
    if not args.voices.exists():
        raise SystemExit(f"Missing {args.voices}. Copy voices.example.json to voices.json and paste the voice ID.")
    voice_id = str(json.loads(args.voices.read_text()).get(args.voice, "")).strip()
    if not voice_id or "PASTE_" in voice_id:
        raise SystemExit(f"Paste a real voice ID for '{args.voice}' in {args.voices}")

    chunks = chunk(parse_paragraphs(args.script.read_text(), keep_tags="v3" in args.model, pronounce=load_pronounce(args.pronounce)))
    out = args.out or (HERE / "out" / f"{args.script.stem}.mp3")
    part_dir = out.parent / f"{out.stem}-parts"
    part_dir.mkdir(parents=True, exist_ok=True)

    stability = args.stability if args.stability is not None else (0.5 if "v3" in args.model else 0.75)
    settings = {"stability": stability, "similarity_boost": args.similarity, "style": args.style, "use_speaker_boost": True}
    if "v3" in args.model:  # v3 takes only stability
        settings = {"stability": stability}

    parts, ids = [], []
    for i, text in enumerate(chunks, 1):
        audio, rid = render(api_key, voice_id, text, args.model, ids, None, args.lang, settings)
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
