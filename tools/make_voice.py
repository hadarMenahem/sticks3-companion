"""
Make Cherry's voice files from SCRIPT.md with the ElevenLabs API.

Reads every line in SCRIPT.md's tables, sends the Hebrew text (tags included) to
ElevenLabs, and saves it as audio/<id>.mp3. Files that already exist are skipped,
so running it again never pays twice for the same line.

Only uses Python's standard library: no pip install needed.

Usage (put SCRIPT.md next to this file, or run it from the cherry-firmware folder):
    python make_voice.py --dry-run          # list the lines and count characters, no API calls
    python make_voice.py --only greet_01    # make one line, to check the sound
    python make_voice.py                    # make everything not made yet
    python make_voice.py --redo happy_02    # make one line again (overwrites it)

By default it skips lines that say Cherry's name (marked ⚑, she may rename her) and the
fb_ chat-mode lines. Add --all to include them.

Your API key is asked for when it runs (or read from the ELEVENLABS_API_KEY environment
variable). It is never saved to a file.
"""

import argparse
import getpass
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

# ---- Voice settings (match what sounded good in the ElevenLabs website, 2026-11-25) ----
VOICE_ID = ""                  # paste the "Dalit - Natural Israeli Hebrew" voice ID here, or use --voice
MODEL_ID = "eleven_v4"
LANGUAGE = "he"
STABILITY = 0.5                # website slider in the middle
SIMILARITY = 0.75              # website slider at about three quarters
OUTPUT_FORMAT = "mp3_44100_128"  # good quality; we shrink the files later for the stick
PAUSE_SECONDS = 1.0            # wait between requests, to be gentle with the API

HERE = os.path.dirname(os.path.abspath(__file__))
# Works in the repo (SCRIPT.md one folder up) or with both files side by side in one folder.
ROOT = HERE if os.path.exists(os.path.join(HERE, "SCRIPT.md")) else os.path.dirname(HERE)
SCRIPT = os.path.join(ROOT, "SCRIPT.md")
OUT_DIR = os.path.join(ROOT, "audio")

ROW = re.compile(r"^\|\s*`([a-z0-9_]+)`\s*\|([^|]+)\|([^|]*)\|([^|]*)\|")


def read_lines():
    """Returns a list of (id, hebrew_text, notes) from SCRIPT.md's tables."""
    lines = []
    with open(SCRIPT, encoding="utf-8") as f:
        for row in f:
            m = ROW.match(row)
            if m:
                lines.append((m.group(1), m.group(2).strip(), m.group(4).strip()))
    return lines


def speak(key, voice_id, text, with_language=True):
    url = (f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
           f"?output_format={OUTPUT_FORMAT}")
    body = {
        "text": text,
        "model_id": MODEL_ID,
        "voice_settings": {"stability": STABILITY, "similarity_boost": SIMILARITY},
    }
    if with_language:
        body["language_code"] = LANGUAGE
    req = urllib.request.Request(
        url, data=json.dumps(body).encode("utf-8"), method="POST",
        headers={"xi-api-key": key, "Content-Type": "application/json", "Accept": "audio/mpeg"})
    with urllib.request.urlopen(req, timeout=120) as resp:
        return resp.read()


def main():
    # Windows consoles may not print Hebrew by default.
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass
    ap = argparse.ArgumentParser(description="Make Cherry's voice files with ElevenLabs.")
    ap.add_argument("--dry-run", action="store_true", help="only list lines and count characters")
    ap.add_argument("--only", nargs="+", metavar="ID", help="make only these line IDs")
    ap.add_argument("--redo", nargs="+", metavar="ID", help="make these line IDs again, overwriting")
    ap.add_argument("--all", action="store_true", help="include ⚑ name lines and fb_ chat lines")
    ap.add_argument("--voice", default=VOICE_ID, help="ElevenLabs voice ID")
    args = ap.parse_args()

    lines = read_lines()
    known = {i for i, _, _ in lines}
    wanted = set((args.only or []) + (args.redo or []))
    unknown = wanted - known
    if unknown:
        sys.exit(f"Not in SCRIPT.md: {', '.join(sorted(unknown))}")

    todo = []
    for line_id, text, notes in lines:
        if wanted:
            if line_id not in wanted:
                continue
        elif not args.all and (line_id.startswith("fb_") or "⚑" in notes):
            continue
        path = os.path.join(OUT_DIR, line_id + ".mp3")
        if os.path.exists(path) and not (args.redo and line_id in args.redo):
            continue
        todo.append((line_id, text, path))

    chars = sum(len(t) for _, t, _ in todo)
    print(f"{len(lines)} lines in SCRIPT.md. To make now: {len(todo)} lines, {chars} characters.")
    if args.dry_run:
        for line_id, text, _ in todo:
            print(f"  {line_id:<18} {text}")
        return
    if not todo:
        print("Nothing to do: every line already has a file in audio/.")
        return

    voice_id = args.voice.strip()
    if not voice_id:
        voice_id = input("Paste the voice ID (voice page in ElevenLabs > 'Copy voice ID'): ").strip()
    key = os.environ.get("ELEVENLABS_API_KEY") or getpass.getpass(
        "Paste your ElevenLabs API key (hidden; right-click to paste, then Enter): ")
    # Ctrl+V in the hidden prompt on Windows adds an invisible control character instead of
    # pasting. Keep only normal visible characters.
    key = "".join(c for c in key if c.isprintable() and not c.isspace())
    if not key:
        sys.exit("No API key was entered. Run again and right-click to paste it.")
    print(f"Key received: {len(key)} characters, starts with {key[:3]}...")

    os.makedirs(OUT_DIR, exist_ok=True)
    use_language = True
    done = 0
    for n, (line_id, text, path) in enumerate(todo, 1):
        print(f"[{n}/{len(todo)}] {line_id} ...", end=" ", flush=True)
        try:
            try:
                audio = speak(key, voice_id, text, use_language)
            except urllib.error.HTTPError as e:
                if e.code in (400, 422) and use_language:
                    # In case this model does not accept a language code: try once without it.
                    audio = speak(key, voice_id, text, False)
                    use_language = False
                    print("(no language code)", end=" ")
                else:
                    raise
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")[:300]
            print(f"failed: HTTP {e.code} {detail}")
            if "<html>" in detail:
                print("This error comes before ElevenLabs reads the request: usually the API key")
                print("has a wrong character in it. Check it was pasted once, with right-click.")
            if e.code in (401, 402, 403, 429):
                print("Stopping: check the API key, your credits, or wait a minute and run again.")
                break
            continue
        except urllib.error.URLError as e:
            print(f"failed: {e.reason}. Stopping; run again to continue.")
            break
        with open(path, "wb") as f:
            f.write(audio)
        done += 1
        print(f"ok ({len(audio) // 1024} KB)")
        time.sleep(PAUSE_SECONDS)

    print(f"Made {done} files in {OUT_DIR}. Run again any time to make the rest.")


if __name__ == "__main__":
    main()
