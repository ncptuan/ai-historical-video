#!/usr/bin/env python3
"""Vbee Text to Speech (realtime API) client, used by render_voice.py --engine vbee.

Docs: https://api-docs.vbee.vn/vbee-api/text-to-speech/realtime-api
  POST https://api.vbee.vn/v1/tts   headers: Authorization: Bearer <token>, App-Id: <app id>
  Body: text (<= 300 chars), mode "sync", voiceCode, outputFormat, bitrate, speed (0.25-1.9)
  Response: audio bytes streamed back (no URL, no polling).

Credentials (environment first, then .env beside this file):
    VBEE_TOKEN    access token (JWT) from https://studio.vbee.vn/apps
    VBEE_APP_ID   app id of the same app

Quick test:
    python3 vbee_tts.py "Xin chào, đây là giọng Vbee." --out /tmp/vbee_test.mp3
    python3 vbee_tts.py --list-voices            # Vietnamese voices on your account
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
TTS_URL = "https://api.vbee.vn/v1/tts"
VOICES_URL = "https://vbee.vn/api/public/v1/voices"
MAX_CHARS = 300  # hard limit of the realtime endpoint
DEFAULT_VOICE = "hn_female_ngochuyen_full_48k-fhg"  # HN - Ngọc Huyền (realtime supports 5 voices, all female)
UA = "ai-historical-video"


def _load_env(path: Path) -> None:
    if not path.exists():
        return
    for raw in path.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def credentials() -> tuple[str, str]:
    _load_env(HERE / ".env")
    token = os.environ.get("VBEE_TOKEN", "").strip()
    app_id = os.environ.get("VBEE_APP_ID", "").strip()
    if not token or not app_id:
        raise SystemExit(
            "Set VBEE_TOKEN and VBEE_APP_ID (export them, or put them in "
            f"{HERE / '.env'}). Create both at https://studio.vbee.vn/apps"
        )
    return token, app_id


def split_text(text: str, limit: int = MAX_CHARS) -> list[str]:
    """Cut text into pieces of <= limit characters, at sentence end, then comma/semicolon, then space."""
    text = " ".join(text.split())
    pieces: list[str] = []
    while len(text) > limit:
        window = text[:limit]
        cut = -1
        for pattern in (r"[.?!…]\s", r"[,;:]\s", r"\s"):
            hits = [m.end() for m in re.finditer(pattern, window)]
            if hits:
                cut = hits[-1]
                break
        if cut <= 0:
            cut = limit
        pieces.append(text[:cut].strip())
        text = text[cut:].strip()
    if text:
        pieces.append(text)
    return pieces


def _synth_once(piece: str, voice: str, speed: float, bitrate: int, fmt: str, tries: int) -> bytes:
    token, app_id = credentials()
    body = {"text": piece, "mode": "sync", "voiceCode": voice, "outputFormat": fmt, "bitrate": bitrate, "speed": speed}
    last: Exception | None = None
    for attempt in range(1, tries + 1):
        req = urllib.request.Request(
            TTS_URL,
            data=json.dumps(body).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {token}",
                "App-Id": app_id,
                "Content-Type": "application/json",
                "User-Agent": UA,
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                audio = resp.read()
                ctype = resp.headers.get("Content-Type", "")
            if "json" in ctype or audio[:1] == b"{":
                last = RuntimeError(f"JSON instead of audio: {audio[:200]!r}")
            elif audio:
                return audio
            else:
                last = RuntimeError("empty audio")
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")
            if exc.code in (400, 401, 403):  # bad token / voice / text / no credit: retrying is useless
                raise SystemExit(f"Vbee {exc.code}: {detail}") from exc
            last = RuntimeError(f"{exc.code} {detail[:120]}")  # 429 (concurrency), 5xx: retry
        except Exception as exc:  # network stall
            last = exc
        if attempt < tries:
            wait = min(3 * 2 ** (attempt - 1), 30)
            print(f"  vbee retry {attempt}/{tries - 1} in {wait}s ({last!r:.100})", flush=True)
            time.sleep(wait)
    raise SystemExit(f"Vbee TTS failed after {tries} tries on: {piece[:60]!r} ({last!r})")


# The Batch API wants a webhookUrl in the body. We poll instead, so the webhook only needs to be a valid URL.
# Override with VBEE_WEBHOOK_URL if Vbee rejects this one. Vbee POSTs job metadata (ids, audio link) to it.
WEBHOOK_URL = os.environ.get("VBEE_WEBHOOK_URL", "https://example.com/vbee-callback")


def _api_json(req: urllib.request.Request, timeout: int = 60) -> dict:
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as exc:
        raise SystemExit(f"Vbee {exc.code}: {exc.read().decode(errors='replace')}") from exc


def _synth_async(text: str, voice: str, speed: float, bitrate: int, wait: int = 300) -> bytes:
    """Batch API (mode async, up to 100,000 chars): create a request, poll it, download the mp3."""
    token, app_id = credentials()
    headers = {"Authorization": f"Bearer {token}", "App-Id": app_id, "Content-Type": "application/json", "User-Agent": UA}
    body = {"text": text, "mode": "async", "voiceCode": voice, "outputFormat": "mp3", "bitrate": bitrate,
            "speed": speed, "webhookUrl": WEBHOOK_URL}
    created = _api_json(urllib.request.Request(TTS_URL, data=json.dumps(body).encode(), headers=headers, method="POST"))
    request_id = created.get("requestId")
    if not request_id:
        raise SystemExit(f"Vbee async: no requestId in {created!r}")
    deadline = time.time() + wait
    while time.time() < deadline:
        time.sleep(2)
        info = _api_json(urllib.request.Request(f"{TTS_URL}/requests/{request_id}", headers=headers))
        status = str(info.get("status", "")).upper()
        if status == "COMPLETED" and info.get("audioLink"):
            link = urllib.request.Request(info["audioLink"], headers={"User-Agent": UA})
            with urllib.request.urlopen(link, timeout=60) as resp:  # link lives only 3 minutes: download at once
                return resp.read()
        if status in ("FAILED", "FAILURE", "ERROR") or info.get("error_code"):
            raise SystemExit(f"Vbee async failed: {info!r}")
    raise SystemExit(f"Vbee async: request {request_id} not done after {wait}s")


def vbee_render(text: str, voice: str = DEFAULT_VOICE, speed: float = 1.0, bitrate: int = 128, tries: int = 4, mode: str = "auto") -> bytes:
    """Text of any length -> mp3 bytes.
    mode sync: realtime API, <= 300 chars per call (longer text is cut and joined).
    mode async: Batch API, create + poll + download. mode auto: sync, fall back to async if the package lacks realtime."""
    if mode == "async":
        return _synth_async(" ".join(text.split()), voice, speed, bitrate)
    if mode == "auto":
        try:
            return vbee_render(text, voice, speed, bitrate, tries, "sync")
        except SystemExit as exc:
            if "not supported in user package" not in str(exc):
                raise
            print("  vbee: realtime not in this package, using async (Batch) API", flush=True)
            return _synth_async(" ".join(text.split()), voice, speed, bitrate)
    pieces = split_text(text)
    if not pieces:
        raise SystemExit("Vbee: empty text.")
    if len(pieces) == 1:
        return _synth_once(pieces[0], voice, speed, bitrate, "mp3", tries)
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise SystemExit("ffmpeg is required to join text longer than 300 characters.")
    with tempfile.TemporaryDirectory() as tmp:
        files = []
        for i, piece in enumerate(pieces):
            f = Path(tmp) / f"p{i:02d}.mp3"
            f.write_bytes(_synth_once(piece, voice, speed, bitrate, "mp3", tries))
            files.append(f)
        listing = Path(tmp) / "list.txt"
        listing.write_text("".join(f"file '{f}'\n" for f in files))
        joined = Path(tmp) / "joined.mp3"
        subprocess.run(
            [ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", str(listing), "-c:a", "libmp3lame", "-b:a", f"{bitrate}k", str(joined)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        return joined.read_bytes()


def list_voices(language: str = "vi-VN", ownership: str = "VBEE") -> None:
    token, app_id = credentials()
    cursor = ""
    while True:
        query = {"language_code": language, "voice_ownership": ownership, "limit": 100}
        if cursor:
            query["cursor"] = cursor
        req = urllib.request.Request(
            f"{VOICES_URL}?{urllib.parse.urlencode(query)}",
            headers={"Authorization": f"Bearer {token}", "App-Id": app_id, "User-Agent": UA},
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.load(resp)
        except urllib.error.HTTPError as exc:
            raise SystemExit(f"Vbee {exc.code}: {exc.read().decode(errors='replace')}") from exc
        result = data.get("result", {})
        for v in result.get("voices", []):
            print(f"{v.get('code'):45} {v.get('gender', ''):7} x{v.get('credit_factor', '?')}  {v.get('name', '')}")
        page = result.get("pagination", {})
        if not page.get("has_next_page"):
            break
        cursor = page.get("next_cursor", "")


def main() -> None:
    ap = argparse.ArgumentParser(description="Vbee TTS: one text to one mp3.")
    ap.add_argument("text", nargs="?", help="text to read (any length)")
    ap.add_argument("--out", type=Path, default=Path("vbee_test.mp3"))
    ap.add_argument("--voice", default=DEFAULT_VOICE, help="Vbee voiceCode; realtime supports only 5 voices (see docs)")
    ap.add_argument("--speed", type=float, default=1.0, help="0.25-1.9")
    ap.add_argument("--mode", choices=["auto", "sync", "async"], default="auto", help="auto = realtime, else Batch API")
    ap.add_argument("--list-voices", action="store_true", help="print Vietnamese voices and exit")
    ap.add_argument("--ownership", default="VBEE", choices=["VBEE", "COMMUNITY", "PERSONAL"], help="with --list-voices")
    args = ap.parse_args()
    if args.list_voices:
        list_voices(ownership=args.ownership)
        return
    if not args.text:
        ap.error("give the text to read, or --list-voices")
    audio = vbee_render(args.text, args.voice, args.speed, mode=args.mode)
    args.out.write_bytes(audio)
    print(f"{len(args.text)} chars -> {args.out} ({len(audio)} bytes)", file=sys.stderr)


if __name__ == "__main__":
    main()
