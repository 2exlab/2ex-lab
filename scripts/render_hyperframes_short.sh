#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUTPUT="${1:-$ROOT/artifacts/hyperframes/short-001}"
VOICEOVER="${2:-}"
TTS_VOICE="${HYPERFRAMES_TTS_VOICE:-pf_dora}"
TTS_SPEED="${HYPERFRAMES_TTS_SPEED:-0.95}"

if [[ "$OUTPUT" != /* ]]; then
  OUTPUT="$ROOT/$OUTPUT"
fi
if [[ -n "$VOICEOVER" && "$VOICEOVER" != /* ]]; then
  VOICEOVER="$ROOT/$VOICEOVER"
fi

for command in python3 node npx ffmpeg ffprobe; do
  if ! command -v "$command" >/dev/null 2>&1; then
    printf 'Required command not found: %s\n' "$command" >&2
    exit 1
  fi
done

if ! python3 -c 'import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)'; then
  printf 'Python >=3.10 required.\n' >&2
  exit 1
fi

node -e '
const [major, minor] = process.versions.node.split(".").map(Number);
if (major < 22 || (major === 22 && minor < 19)) {
  console.error("Node.js >=22.19.0 required; found " + process.versions.node);
  process.exit(1);
}
'

export HYPERFRAMES_NO_TELEMETRY=1

python3 "$ROOT/scripts/build_hyperframes_short.py" --output "$OUTPUT"

REPORT_DIR="$OUTPUT/reports"
mkdir -p "$REPORT_DIR"

cd "$OUTPUT"
npx --yes hyperframes@0.10.15 browser ensure
npx --yes hyperframes@0.10.15 doctor --json > "$REPORT_DIR/doctor.json"

python3 - "$REPORT_DIR/doctor.json" <<'PY'
import json
import sys
from pathlib import Path

report = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
checks = {item.get("name"): item.get("ok") for item in report.get("checks", [])}
missing = [name for name in ("FFmpeg", "FFprobe") if checks.get(name) is not True]
if missing:
    raise SystemExit("HyperFrames requirements failed: " + ", ".join(missing))
PY

mkdir -p "$OUTPUT/assets"
if [[ -z "$VOICEOVER" ]]; then
  # Keep TTS dependencies isolated from the Astro site and the system Python.
  VOICE_ENV="$OUTPUT/.venv"
  if [[ ! -x "$VOICE_ENV/bin/python" ]]; then
    python3 -m venv "$VOICE_ENV"
  fi
  "$VOICE_ENV/bin/python" -m pip install --disable-pip-version-check --quiet kokoro-onnx soundfile
  export HYPERFRAMES_PYTHON="$VOICE_ENV/bin/python"
  VOICEOVER="$OUTPUT/assets/voiceover.wav"
  npx --yes hyperframes@0.10.15 tts --text-file "$OUTPUT/narration.txt" \
    --voice "$TTS_VOICE" --lang pt-br --speed "$TTS_SPEED" \
    --output "$VOICEOVER" --json > "$REPORT_DIR/tts.json"
  python3 - "$REPORT_DIR/tts.json" <<'PY'
import json
import sys
from pathlib import Path

result = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
if result.get("langApplied") is not True:
    raise SystemExit(
        "Installed kokoro-onnx does not confirm pt-BR phonemization; refusing to render "
        "a potentially mispronounced narration."
    )
if float(result.get("durationSeconds", 0)) <= 0:
    raise SystemExit("HyperFrames TTS returned an invalid audio duration.")
PY
else
  if [[ ! -f "$VOICEOVER" ]]; then
    printf 'Voiceover file not found: %s\n' "$VOICEOVER" >&2
    exit 1
  fi
fi

npx --yes hyperframes@0.10.15 transcribe "$VOICEOVER" --dir "$OUTPUT" \
  --engine whisper --model tiny --language pt --json > "$REPORT_DIR/transcribe.json"

python3 "$ROOT/scripts/build_hyperframes_short.py" --output "$OUTPUT" \
  --voiceover "$VOICEOVER" --transcript-file "$OUTPUT/transcript.json"


CHECK_EXIT=0
npx --yes hyperframes@0.10.15 check --json --safe-zone shorts --at-transitions > "$REPORT_DIR/check.json" || CHECK_EXIT=$?

python3 - "$REPORT_DIR/check.json" "$CHECK_EXIT" <<'PY'
import json
import sys
from pathlib import Path

report = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
check_exit = int(sys.argv[2])
for section in ("lint", "runtime", "layout", "motion", "contrast", "craft", "audio"):
    result = report.get(section)
    if isinstance(result, dict):
        print("  {}: errors={} warnings={} info={}".format(
            section, result.get("errorCount", 0), result.get("warningCount", 0), result.get("infoCount", 0)
        ))
        for finding in result.get("findings", []):
            if finding.get("severity") in ("warning", "error"):
                print("    {}[{}]: {}".format(
                    finding.get("severity"), finding.get("code", "unknown"), finding.get("message", "")
                ))
if check_exit != 0 or report.get("ok") is not True or report.get("browserSkipped") is not False:
    raise SystemExit("HyperFrames check did not pass; full report preserved at reports/check.json.")
PY

npx --yes hyperframes@0.10.15 snapshot --at 0,3,8
mkdir -p "$OUTPUT/renders"
VIDEO="$OUTPUT/renders/short-001-review.mp4"
npx --yes hyperframes@0.10.15 render --quality draft --output "$VIDEO"

test -s "$VIDEO"
DIMENSIONS="$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=s=x:p=0 "$VIDEO")"
if [[ "$DIMENSIONS" != "1080x1920" ]]; then
  printf 'Unexpected video dimensions: %s\n' "$DIMENSIONS" >&2
  exit 1
fi
DURATION="$(ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "$VIDEO")"

printf '\nReview render ready:\n%s\nDimensions: %s\nDuration: %s seconds\n' "$VIDEO" "$DIMENSIONS" "$DURATION"
printf 'No upload, share, publish, deploy, or public preview was performed.\n'
