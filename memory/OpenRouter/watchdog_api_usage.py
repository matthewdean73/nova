#!/usr/bin/env python3
import os
import re
import datetime

def check_api_watchdog():
    try:
        with open("memory/OpenRouter/api_usage.md", "r") as f:
            content = f.read()
        
        # Extract current values
        monthly_budget = int(re.search(r'monthly_budget:\s*\$(\d+)', content).group(1))
        spent = int(re.search(r'spent:\s*\$(\d+)', content).group(1))
        
        # Check 80% threshold
        if spent >= monthly_budget * 0.8:
            alert = f"API usage reached {spent:}/${monthly_budget} (80% threshold)"
            print("ALERT:", alert)
            return {"alert": alert}
        return {"alert": None}
    except Exception as e:
        print("Watchdog error:", str(e))
        return {"alert": f"Watchdog failed: {str(e)}"}

if __name__ == "__main__":
    check_api_watchdog()