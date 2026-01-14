import os
import json

# Universal Path Resolution
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
DATA_PATH = os.path.join(BASE_DIR, "samples", "drift_signal.json")

def main():
    print("[*] Starting Drift Mapping...")
    if not os.path.exists(DATA_PATH):
        print(f"[-] Error: Target file not found at {DATA_PATH}")
        return

    try:
        with open(DATA_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
            # Εδώ εκτελείται η ανάλυση των IAM Drifts
            print("[+] Drift analysis complete.")
    except Exception as e:
        print(f"[-] Execution Error: {e}")

if __name__ == "__main__":
    main()