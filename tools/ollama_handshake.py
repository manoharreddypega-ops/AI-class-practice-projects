import requests
import json
import sys

# Handshake Script: Verifying Ollama Connectivity

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "codellama"

def check_ollama():
    print(f"--- Checking Ollama Connection ({OLLAMA_URL}) ---")
    
    # 1. Check if server is up
    try:
        # Just checking root or tags to see if it responds
        resp = requests.get("http://localhost:11434/")
        if resp.status_code == 200:
            print("[PASS] Ollama server is reachable.")
        else:
            print(f"[FAIL] Ollama server returned status {resp.status_code}")
            sys.exit(1)
    except Exception as e:
        print(f"[FAIL] Could not connect to Ollama: {e}")
        print("Please ensure Ollama is running (e.g. 'ollama serve').")
        sys.exit(1)

    # 2. Check if model exists (by trying a tiny generation)
    print(f"--- Checking Model '{MODEL}' ---")
    payload = {
        "model": MODEL,
        "prompt": "Hello",
        "stream": False
    }
    
    try:
        resp = requests.post(OLLAMA_URL, json=payload)
        if resp.status_code == 200:
            print(f"[PASS] Model '{MODEL}' is ready.")
            print("Response:", resp.json().get('response', '').strip())
        else:
            print(f"[FAIL] Model check failed: {resp.text}")
            if "model" in resp.text and "not found" in resp.text:
                print(f"Please run: ollama pull {MODEL}")
            sys.exit(1)
            
    except Exception as e:
        print(f"[FAIL] Error invoking model: {e}")
        sys.exit(1)

    print("--- Handshake SUCCESS: Ollama is ready ---")

if __name__ == "__main__":
    check_ollama()
