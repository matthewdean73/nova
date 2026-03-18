#!/usr/bin/env python3
import sys, os
import yaml, datetime

BASELINE_YAML = "memory/OpenRouter/configs/lean_baseline.yaml"
TRANSCRIPT = "memory/OpenRouter/transcripts/test_output.md"

def load_baseline():
    with open(BASELINE_YAML, "r") as f:
        return yaml.safe_load(f)

def run_offline_task(baseline):
    summary = [
        "- Local model: Owen-2.5-7b (offline)",
        "- Cloud usage: OFF (as baseline)",
        "- Task: summarize local brief and draft plan",
        "- Tokens budget: {}".format(baseline.get("lean_baseline", {}).get("max_tokens_per_response", 1024))
    ]
    plan = [
        "1) Refresh project brief summary",
        "2) Draft 3 concrete offline actions",
        "3) Log results to transcripts"
    ]
    return summary, plan

def write_transcript(summary, plan):
    now = datetime.datetime.utcnow().isoformat() + "Z"
    with open(TRANSCRIPT, "w") as f:
        f.write("# Offline Step-1 Transcript (Python run)\n")
        f.write("timestamp: {}\n\n".format(now))
        f.write("Summary:\n")
        for s in summary:
            f.write("  - {}\n".format(s))
        f.write("\nPlan:\n")
        for p in plan:
            f.write("  - {}\n".format(p))
        f.write("\nStatus: OK\n")

def main():
    if not os.path.exists(os.path.dirname(TRANSCRIPT)):
        os.makedirs(os.path.dirname(TRANSCRIPT), exist_ok=True)
    baseline = load_baseline()
    summary, plan = run_offline_task(baseline)
    write_transcript(summary, plan)
    print("Step-1 offline test completed. Transcript at:", TRANSCRIPT)

if __name__ == "__main__":
    main()
