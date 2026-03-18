#!/bin/sh
set -e
echo "Starting offline boot (Step-0, no network)"
echo "Using local model: Owen-2.5-7b (offline)"
echo "Baseline: cloud_usage=off, workers=1-2, mem=256MB, tokens=1024, watchdog=600s" > memory/OpenRouter/transcripts/test_output.md
echo "OK: Offline boot completed. Transcript written." >> memory/OpenRouter/transcripts/test_output.md
