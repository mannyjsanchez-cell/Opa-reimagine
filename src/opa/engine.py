"""
Opa Engine - Core orchestration for commercial-grade video generation.
Handles multi-model backends, presets, voice integration, and pipelines.
"""

from typing import Optional, Dict, Any, List
from pathlib import Path
from loguru import logger
import yaml

class OpaEngine:
    def __init__(self, config_path: str = "config/opa.yaml"):
        self.config = self._load_config(config_path)
        self.backends = {}
        self._init_backends()
        logger.info("Opa Engine initialized - commercial grade ready")

    def _load_config(self, path: str) -> Dict:
        try:
            with open(path) as f:
                return yaml.safe_load(f) or {}
        except FileNotFoundError:
            logger.warning(f"Config {path} not found, using defaults")
            return {
                "default_model": "wan2.2",
                "output_dir": "./outputs",
                "presets_dir": "./presets"
            }

    def _init_backends(self):
        from .backends.wan import WanBackend
        from .backends.comfy import ComfyBackend
        from .backends.ltx import LTXBackend
        self.backends["wan2.2"] = WanBackend(self.config)
        self.backends["comfy"] = ComfyBackend(self.config)
        self.backends["ltx"] = LTXBackend(self.config)
        logger.info(f"Loaded backends: {list(self.backends.keys())}")

    def generate(
        self,
        prompt: str,
        mode: str = "text_to_video",
        model: str = None,
        image_path: Optional[str] = None,
        voice_text: Optional[str] = None,
        voice_id: str = "en-US-AriaNeural",
        preset: Optional[str] = None,
        duration: int = 5,
        resolution: str = "720p",
        **kwargs
    ) -> Dict[str, Any]:
        """Main generation entry point."""
        model = model or self.config.get("default_model", "wan2.2")
        backend = self.backends.get(model)
        if not backend:
            raise ValueError(f"Unknown model backend: {model}. Available: {list(self.backends.keys())}")

        # Apply preset if provided
        if preset and preset != "none":
            prompt = self._apply_preset(prompt, preset)

        logger.info(f"Generating {mode} with {model}: {prompt[:100]}...")

        # Core video gen
        video_path = backend.generate(
            prompt=prompt,
            mode=mode,
            image_path=image_path,
            duration=duration,
            resolution=resolution,
            **kwargs
        )

        # Voice pipeline if requested
        if voice_text:
            video_path = self._add_voice(video_path, voice_text, voice_id)

        return {
            "status": "completed",
            "video_path": str(video_path),
            "model": model,
            "prompt": prompt,
            "mode": mode
        }

    def _apply_preset(self, prompt: str, preset: str) -> str:
        preset_file = Path(self.config.get("presets_dir", "presets")) / f"{preset}.yaml"
        if preset_file.exists():
            with open(preset_file) as f:
                data = yaml.safe_load(f)
                suffix = data.get("prompt_suffix", "")
                return f"{prompt}. {suffix}".strip()
        logger.warning(f"Preset {preset} not found")
        return prompt

    def _add_voice(self, video_path: str, text: str, voice_id: str) -> str:
        from .voice.pipeline import VoicePipeline
        vp = VoicePipeline()
        return vp.add_speech(video_path, text, voice_id)

# Singleton for easy use
engine = OpaEngine()
