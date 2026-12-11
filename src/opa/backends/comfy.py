"""ComfyUI backend - recommended for Higgsfield-style presets and multi-model."""

from loguru import logger
from pathlib import Path
import httpx

class ComfyBackend:
    def __init__(self, config: dict):
        self.config = config
        self.comfy_url = config.get("comfy_url", "http://127.0.0.1:8188")
        logger.info(f"ComfyBackend pointing at {self.comfy_url}")

    def generate(self, prompt: str, mode: str = "text_to_video", **kwargs) -> str:
        """Submit workflow to local or remote ComfyUI.
        
        Use this for full Higgsfield simulation: load preset workflows from presets/
        for camera control, VFX, multi-model chains, etc.
        """
        output = Path(self.config.get("output_dir", "outputs")) / f"comfy_{hash(prompt) % 10000}.mp4"
        logger.info(f"[Comfy] Queuing {mode} workflow for: {prompt[:80]}")
        
        # Real implementation: load workflow JSON, inject prompt, POST to /prompt, poll history
        # Example with ComfyUI API:
        # workflow = load_preset(kwargs.get("preset"))
        # inject_prompt(workflow, prompt)
        # response = httpx.post(f"{self.comfy_url}/prompt", json={"prompt": workflow})
        
        return str(output)
