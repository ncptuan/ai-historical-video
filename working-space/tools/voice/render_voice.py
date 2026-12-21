#!/usr/bin/env python3
"""Render a one-narrator Vietnamese script to one mp3 via ElevenLabs Text to Speech.

Adapted from the Narron podcast renderer (render_dialogue.py): same .env /
voices.json / chunk / stitch layout, but one voice and the plain TTS endpoint.

Script format: plain text. Paragraphs are separated by a blank line and are never
split mid-paragraph. Lines starting with '#' are ignored.

Usage (--engine edge|azure|vbee|elevenlabs all write voice-parts/s_NNN.mp3 + gap.mp3 + one voice.mp3; edge is free; needs `pip install edge-tts` and ffmpeg):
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


def episode_pronounce_path(script: Path) -> Path:
    """Bảng phiên âm riêng của tập: scenario/<ID>/pronounce.json (script nằm ở scenario/<ID>/script/section_XX/script.vi.txt)."""
    return script.resolve().parent.parent.parent / "pronounce.json"


def load_pronounce(path: Path, episode_path: Path | None = None) -> list[tuple[re.Pattern, str]]:
    """Respell foreign names the way a Vietnamese narrator says them (longest key first).
    Bảng chung (tools/voice/pronounce.json) cộng bảng riêng của tập; mục của tập thắng khi trùng khoá."""
    table = json.loads(path.read_text()) if path.exists() else {}
    if episode_path is not None and episode_path.exists():
        table.update(json.loads(episode_path.read_text()))
    if not table:
        return []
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


def render(api_key: str, voice_id: str, text: str, model: str, prev_ids: list[str], next_text: str | None, lang: str = "", settings: dict | None = None, seed: int | None = None) -> tuple[bytes, str | None]:
    body: dict = {"text": text, "model_id": model}
    if seed is not None:
        body["seed"] = seed  # same text + seed = near-repeatable take; change it to re-roll a bad take
    # multilingual_v2 has no language_code (it guesses from text); v3 / turbo / flash accept it.
    if settings:
        body["voice_settings"] = settings
    if lang and model != "eleven_multilingual_v2":
        body["language_code"] = lang
    if prev_ids and "v3" not in model:  # v3 rejects request stitching (400 unsupported_model)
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
SENTENCE_RE = re.compile(r"(?<=[.?!…])(?<!\b[A-Z]\.)\s+")  # not after an initial like "A. Lange"


def split_sentences(paras: list[str]) -> list[str]:
    return [s for p in paras for s in SENTENCE_RE.split(p) if s.strip()]


LEAD_TAG_RE = re.compile(r"^(\[[^\]\n]{1,40}\])\s*")


def split_sentences_tagged(paras: list[str]) -> list[str]:
    """Like split_sentences, but every sentence carries the latest [tag] (v3 emotion) before it,
    because each sentence is now a separate request. Tags sit at the start of a script line."""
    out, tag = [], ""
    for p in paras:
        for sent in (x for x in SENTENCE_RE.split(p) if x.strip()):
            m = LEAD_TAG_RE.match(sent)
            if m:
                tag = m.group(1) + " "
            else:
                sent = tag + sent
            out.append(sent)
    return out


def edge_render(text: str, voice: str, rate: str, timeout: float = 25, tries: int = 6, pitch: str = "+0Hz", volume: str = "+0%") -> bytes:
    """One sentence through edge-tts. A long request can stall and silently drop its tail,
    so we send one sentence at a time, time it out, and retry."""
    try:
        import edge_tts
    except ImportError:
        raise SystemExit("edge-tts is not installed: pip install edge-tts")

    async def once() -> bytes:
        audio = b""
        async for msg in edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, volume=volume).stream():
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
        if attempt < tries:
            wait = min(5 * 2 ** (attempt - 1), 60)  # 5, 10, 20, 40, 60 s: ride out rate limits
            print(f"  retry {attempt}/{tries - 1} in {wait}s ({last!r:.80})", flush=True)
            time.sleep(wait)
    raise SystemExit(f"edge-tts failed after {tries} tries on: {text[:60]!r} ({last!r})")


def azure_render(text: str, voice: str, rate: str, tries: int = 4) -> bytes:
    """One sentence through the official Azure AI Speech REST API (no SDK needed).
    Output format matches Edge, so silence/trim/stitch work unchanged."""
    from xml.sax.saxutils import escape
    key = os.environ.get("AZURE_SPEECH_KEY", "").strip()
    region = os.environ.get("AZURE_SPEECH_REGION", "").strip()
    if not key or not region:
        raise SystemExit(f"Set AZURE_SPEECH_KEY and AZURE_SPEECH_REGION in {HERE / '.env'}")
    ssml = (
        f"<speak version='1.0' xml:lang='vi-VN'><voice name='{voice}'>"
        f"<prosody rate='{rate}'>{escape(text)}</prosody></voice></speak>"
    )
    last: Exception | None = None
    for attempt in range(1, tries + 1):
        req = urllib.request.Request(
            f"https://{region}.tts.speech.microsoft.com/cognitiveservices/v1",
            data=ssml.encode("utf-8"),
            headers={
                "Ocp-Apim-Subscription-Key": key,
                "Content-Type": "application/ssml+xml",
                "X-Microsoft-OutputFormat": "audio-24khz-48kbitrate-mono-mp3",
                "User-Agent": "ai-historical-video",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                audio = resp.read()
                if audio:
                    return audio
                last = RuntimeError("empty audio")
        except urllib.error.HTTPError as exc:
            if exc.code in (400, 401, 403):  # bad key/region/SSML or quota: retrying is useless
                raise SystemExit(f"Azure {exc.code}: {exc.read().decode(errors='replace')}")
            last = exc
        except Exception as exc:
            last = exc
        if attempt < tries:
            time.sleep(2 * attempt)
    raise SystemExit(f"Azure TTS failed after {tries} tries on: {text[:60]!r} ({last!r})")


def silence(path: Path, seconds: float, rate: int = 24000, bitrate: str = "48k") -> None:
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise SystemExit("ffmpeg is required for --engine edge (pauses between sentences).")
    subprocess.run(
        [ffmpeg, "-y", "-f", "lavfi", "-i", f"anullsrc=r={rate}:cl=mono", "-t", str(seconds),
         "-c:a", "libmp3lame", "-b:a", bitrate, str(path)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )


TRIM_FILTER = (
    "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,"
    "areverse,"
    "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,"
    "areverse"
)


def trim_silence(src: Path, dst: Path, rate: int = 24000, bitrate: str = "48k") -> None:
    """Edge pads every sentence with ~0.2 s of silence before and ~0.85 s after. Cut it,
    so --pause is the only gap between sentences."""
    subprocess.run(
        [shutil.which("ffmpeg") or "ffmpeg", "-y", "-i", str(src), "-af", TRIM_FILTER,
         "-ar", str(rate), "-ac", "1", "-c:a", "libmp3lame", "-b:a", bitrate, str(dst)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )


def eleven_setup(args: argparse.Namespace) -> dict:
    """ElevenLabs settings shared by every sentence request."""
    load_env(HERE / ".env")
    api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not api_key:
        raise SystemExit(f"Set ELEVENLABS_API_KEY in {HERE / '.env'}")
    if not args.voices.exists():
        raise SystemExit(f"Missing {args.voices}. Copy voices.example.json to voices.json and paste the voice ID.")
    voice_id = str(json.loads(args.voices.read_text()).get(args.voice, "")).strip()
    if not voice_id or "PASTE_" in voice_id:
        raise SystemExit(f"Paste a real voice ID for '{args.voice}' in {args.voices}")
    stability = args.stability if args.stability is not None else (0.5 if "v3" in args.model else 0.75)
    settings = {"stability": stability, "similarity_boost": args.similarity, "style": args.style, "use_speaker_boost": True}
    if "v3" in args.model:  # v3 takes only stability
        settings = {"stability": stability}
    return {"api_key": api_key, "voice_id": voice_id, "settings": settings, "ids": []}


def render_edge(args: argparse.Namespace) -> None:
    """One sentence = one request = voice-parts/s_NNN.mp3 for every engine, so the video
    steps (retime, word alignment) work the same whichever voice made the audio."""
    eleven = args.engine == "elevenlabs"
    paras = parse_paragraphs(args.script.read_text(), keep_tags=eleven and "v3" in args.model, pronounce=load_pronounce(args.pronounce, episode_pronounce_path(args.script)))
    sentences = split_sentences_tagged(paras) if eleven else split_sentences(paras)
    el = eleven_setup(args) if eleven else None
    rate_hz, bitrate = (44100, "128k") if args.engine in ("elevenlabs", "vbee") else (24000, "48k")
    out = args.out or (HERE / "out" / f"{args.script.stem}.mp3")
    part_dir = out.parent / f"{out.stem}-parts"
    part_dir.mkdir(parents=True, exist_ok=True)
    gap = part_dir / "gap.mp3"
    silence(gap, args.pause, rate_hz, bitrate)

    parts = []
    for i, text in enumerate(sentences, 1):
        part = part_dir / f"s_{i:03d}.mp3"
        raw = part_dir / f"raw_{i:03d}.mp3"
        txt = part_dir / f"s_{i:03d}.txt"
        # Cache key: plain text for edge (keeps older parts valid); engine+voice+rate prefix for azure,
        # so switching engine never reuses the other engine's audio.
        if eleven:
            key = f"elevenlabs|{args.model}|{el['voice_id']}|{el['settings']}\n{text}"
        elif args.engine == "vbee":
            key = f"vbee|{args.vbee_voice}|{args.speed}\n{text}"
        else:
          key = (text if (args.pitch, args.volume) == ("+0Hz", "+0%") else f"edge|{args.pitch}|{args.volume}|{args.rate}\n{text}") if args.engine == "edge" else f"azure|{args.edge_voice}|{args.rate}\n{text}"
        # Resume: reuse a finished sentence if its text has not changed.
        if part.exists() and part.stat().st_size > 0 and txt.exists() and txt.read_text() == key:
            parts += [part, gap]
            print(f"{part.name}: cached", flush=True)
            continue
        if eleven:
            audio, rid = render(el["api_key"], el["voice_id"], text, args.model, el["ids"], None, args.lang, el["settings"])
            if rid:
                el["ids"].append(rid)
            raw.write_bytes(audio)
        elif args.engine == "vbee":
            from vbee_tts import vbee_render
            raw.write_bytes(vbee_render(text, args.vbee_voice, args.speed, mode=args.vbee_mode))
        else:
            render_fn = azure_render if args.engine == "azure" else edge_render
            raw.write_bytes(render_fn(text, args.edge_voice, args.rate, **({"pitch": args.pitch, "volume": args.volume} if args.engine == "edge" else {})))
        trim_silence(raw, part, rate_hz, bitrate)
        raw.unlink()
        txt.write_text(key)
        parts += [part, gap]
        print(f"{part.name}: {len(text)} chars", flush=True)
    stitch(parts[:-1], out)
    print(f"{len(sentences)} sentences -> {out}")


LONGTAKE_LIMIT = 5000  # eleven_v3 request limit (characters)


def render_longtake(args: argparse.Namespace) -> None:
    """ElevenLabs: the whole chapter in ONE request -> voice-parts/part_01.mp3 (one continuous take,
    no seams between sentences). Then align_longtake.py cuts it into voice-parts/s_NNN.mp3 + timing.json
    + voice.mp3, so every later step sees the same layout as the per-sentence flow."""
    el = eleven_setup(args)
    paras = parse_paragraphs(args.script.read_text(), keep_tags="v3" in args.model, pronounce=load_pronounce(args.pronounce, episode_pronounce_path(args.script)))
    text = " ".join(paras)
    if len(text) > LONGTAKE_LIMIT:
        raise SystemExit(f"Chapter text is {len(text)} characters; one request takes at most {LONGTAKE_LIMIT}. "
                         "Split the chapter, or use --mode sentence.")
    out = args.out or (HERE / "out" / f"{args.script.stem}.mp3")
    part_dir = out.parent / f"{out.stem}-parts"
    part_dir.mkdir(parents=True, exist_ok=True)
    part, key_file = part_dir / "part_01.mp3", part_dir / "part_01.txt"
    key = f"elevenlabs|{args.model}|{el['voice_id']}|{el['settings']}" + (f"|seed={args.seed}" if args.seed is not None else "") + f"\n{text}"
    if part.exists() and part.stat().st_size > 0 and key_file.exists() and key_file.read_text() == key:
        print(f"{part.name}: cached (same text, voice, model, settings)", flush=True)
    else:
        audio, _ = render(el["api_key"], el["voice_id"], text, args.model, [], None, args.lang, el["settings"], args.seed)
        part.write_bytes(audio)
        key_file.write_text(key)
        print(f"{part.name}: {len(text)} chars", flush=True)
    align = HERE.parent / "align" / "align_longtake.py"
    py = Path.home() / ".venvs" / "align" / "bin" / "python"
    if out.name != "voice.mp3" or not py.exists():
        print(f"Next: {py} {align} {out.parent}   (cuts the take into s_NNN.mp3 + timing.json, writes voice.mp3)")
        if out.name != "voice.mp3":
            print("Note: align_longtake.py expects --out to be <section>/voice.mp3.")
        return
    subprocess.run([str(py), str(align), str(out.parent)], check=True)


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
    ap.add_argument("--model", default="eleven_v3", help="default eleven_v3: keeps [tags], best Vietnamese (chosen in test/04)")
    ap.add_argument("--lang", default="vi", help="ISO language code forced on the model (not used by eleven_multilingual_v2)")
    ap.add_argument("--pronounce", type=Path, default=HERE / "pronounce.json", help="name respelling table")
    ap.add_argument("--stability", type=float, default=None, help="default 0.75 (v3: 0.5)")
    ap.add_argument("--seed", type=int, default=None, help="elevenlabs longtake: re-roll a take with a bad pronunciation")
    ap.add_argument("--similarity", type=float, default=0.9)
    ap.add_argument("--style", type=float, default=0.0)
    ap.add_argument("--engine", choices=["elevenlabs", "edge", "azure", "vbee"], default="elevenlabs",
                    help="edge = free Microsoft Edge TTS (unofficial endpoint; licence for commercial use unclear); "
                         "azure = official Azure AI Speech (needs AZURE_SPEECH_KEY/REGION in .env)")
    ap.add_argument("--edge-voice", "--azure-voice", dest="edge_voice", default=EDGE_VOICE,
                    help="edge/azure voice name, e.g. vi-VN-NamMinhNeural")
    ap.add_argument("--vbee-voice", default="hn_female_ngochuyen_full_48k-fhg", help="vbee voiceCode (realtime: 5 female voices; see vbee_tts.py --list-voices)")
    ap.add_argument("--vbee-mode", choices=["auto", "sync", "async"], default="auto", help="vbee: realtime (<=300 chars), Batch API, or auto (realtime, else Batch)")
    ap.add_argument("--speed", type=float, default=1.0, help="vbee speaking speed, 0.25-1.9")
    ap.add_argument("--pitch", default="+0Hz", help="edge: pitch, e.g. +8Hz (higher = brighter) or -5Hz")
    ap.add_argument("--volume", default="+0%", help="edge: volume, e.g. +10%%")
    ap.add_argument("--rate", default="+0%", help="edge/azure speaking rate, e.g. -10%%")
    ap.add_argument("--mode", choices=["auto", "longtake", "sentence"], default="auto",
                    help="longtake = whole chapter in one request, then align_longtake.py cuts it (elevenlabs only, default there); "
                         "sentence = one request per sentence (default for edge/azure; also for elevenlabs when trying one line)")
    ap.add_argument("--pause", type=float, default=0.25, help="edge/azure: seconds of silence between sentences")
    args = ap.parse_args()

    load_env(HERE / ".env")
    mode = args.mode if args.mode != "auto" else ("longtake" if args.engine == "elevenlabs" else "sentence")
    if mode == "longtake":
        if args.engine != "elevenlabs":
            raise SystemExit("--mode longtake is for --engine elevenlabs only.")
        render_longtake(args)
    else:
        render_edge(args)


if __name__ == "__main__":
    main()
