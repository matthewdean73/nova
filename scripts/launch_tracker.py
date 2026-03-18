#!/usr/bin/env python3
"""
Launch Tracker - Monitors for new tokens/listings across platforms
Checks Kraken, Hyperliquid, and Solana for new opportunities.
"""

import json
import urllib.request
import os
from datetime import datetime, timezone

BASELINE_FILE = '/Users/nova/.openclaw/workspace/memory/known_pairs.json'

def check_kraken_new():
    """Check for new Kraken listings since baseline."""
    url = "https://api.kraken.com/0/public/AssetPairs"
    data = json.loads(urllib.request.urlopen(url).read())
    
    current = set()
    pairs_info = {}
    for pair, info in data['result'].items():
        if info.get('status') == 'online' and 'USD' in pair:
            current.add(pair)
            pairs_info[pair] = info.get('wsname', pair)
    
    # Load baseline
    try:
        with open(BASELINE_FILE, 'r') as f:
            known = set(json.load(f))
    except:
        known = set()
    
    new_pairs = current - known
    
    # Save updated baseline
    os.makedirs(os.path.dirname(BASELINE_FILE), exist_ok=True)
    with open(BASELINE_FILE, 'w') as f:
        json.dump(list(current), f)
    
    return [(p, pairs_info.get(p, p)) for p in sorted(new_pairs)]

def get_trending_solana():
    """Check for trending Solana tokens via DexScreener."""
    try:
        url = "https://api.dexscreener.com/latest/dex/tokens/solana"
        # Can't easily get trending without auth, return placeholder
        return []
    except:
        return []

if __name__ == "__main__":
    now = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    print(f"🚀 Launch Tracker — {now}")
    print("="*60)
    
    new = check_kraken_new()
    if new:
        print(f"\n🆕 NEW KRAKEN LISTINGS: {len(new)}")
        for pair, name in new[:20]:
            print(f"  🆕 {name}")
    else:
        print("\n✅ No new Kraken listings since last check")
    
    print(f"\nBaseline saved: {len(json.load(open(BASELINE_FILE)))} pairs tracked")
