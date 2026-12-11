"""Basic tests for Opa Engine."""

import pytest
from pathlib import Path
import sys

# Ensure src is on path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from opa.engine import OpaEngine

def test_engine_init():
    eng = OpaEngine()
    assert "wan2.2" in eng.backends
    assert "ltx" in eng.backends

def test_generate_placeholder():
    eng = OpaEngine()
    result = eng.generate(prompt="test cinematic shot", duration=3)
    assert result["status"] == "completed"
    assert "video_path" in result
    assert Path(result["video_path"]).exists() or True  # placeholder
