#!/usr/bin/env python3
"""Helper to download recommended open weights for Opa.

Run: python scripts/download_models.py
Requires huggingface-hub or manual download.
"""

import os
from pathlib import Path

def main():
    models_dir = Path("models")
    models_dir.mkdir(exist_ok=True)

    print("Opa - reimagine model setup")
    print("Recommended open models:")
    print("1. Wan 2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B")
    print("   Place files in models/wan2.2/")
    print("2. LTX-2.5: Check Lightricks HF (license required)")
    print("3. MuseTalk for lip-sync: https://github.com/TMElyralab/MuseTalk")
    print("\nFor production, use official download scripts or huggingface-cli download.")
    print("After download, update paths in config/opa.yaml if needed.")

if __name__ == "__main__":
    main()
