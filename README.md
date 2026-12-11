# Opa - reimagine

**Commercial-grade open-source AI video generation engine that reimagines Higgsfield-style workflows.**

Opa is a professional video production engine for generating cinematic videos from text, images, or references — with native voice/audio integration, multi-model backends, presets, and production-ready API + UI.

Built to give creators and teams the power of platforms like Higgsfield without vendor lock-in: open weights, self-hosted, commercial-friendly.

## Features

- **Multi-mode generation**: Text-to-Video, Image-to-Video, First/Last Frame control, Video extension, Reference-based consistency
- **Voice & Audio**: Integrated TTS (edge-tts / neural voices), lip-sync (MuseTalk), ambient/foley support, synchronized audio
- **Model backends**: Pluggable adapters for Wan 2.2 (Apache 2.0), LTX-2.5, HunyuanVideo, ComfyUI workflows, and more
- **Cinematic presets**: Camera moves (dolly, orbit, crane, handheld), styles, lighting, aspect ratios (9:16, 16:9, 1:1, etc.)
- **Character & product consistency**: Reference images, Soul-ID style training hooks, multi-shot sequences
- **Production tools**: FastAPI REST API, Gradio Studio UI, Docker deployment, queue/worker architecture
- **Commercial grade**: MIT license, logging, config-driven, scalable, no closed APIs required

## Quick Start

```bash
git clone https://github.com/mannyjsanchez-cell/Opa-reimagine.git
cd Opa-reimagine
pip install -r requirements.txt
# Or: pip install -e .

# Download models (see below)
python scripts/download_models.py  # optional helper

# Run API
python -m opa.api.main
# Studio UI
python -m opa.studio

# Docker
docker compose up
```

Open http://localhost:8000/docs for API, http://localhost:7860 for Studio.

## Model Setup (Commercial Production)

1. **Wan 2.2** (recommended Apache 2.0):
   - Download from https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B or A14B
   - Place in `models/wan2.2/`
   - Integrate official inference or Diffusers pipeline in `src/opa/backends/wan.py`

2. **LTX-2.5** (native audio):
   - Follow Lightricks license (free < $10M revenue)
   - Hugging Face: LTX-Video / LTX-2.5

3. **Lip-sync**:
   - Clone MuseTalk: `git clone https://github.com/TMElyralab/MuseTalk third_party/MuseTalk`
   - Install its deps and point `voice/pipeline.py` to it.

4. **ComfyUI** (optional advanced workflows):
   - Run ComfyUI separately, set `comfy_url` in config.

Config lives in `config/opa.yaml`. Presets in `presets/`.

## Architecture

```
User / API / Studio
        ↓
   Opa Engine (orchestration, presets, voice, routing)
        ↓
 Model Adapters (Wan, LTX, ComfyUI, etc.)
        ↓
   GPU Inference + Post (lip-sync, upscale, audio)
```

## Supported Models (open weights)

| Model       | Strength                  | License     | Notes                  |
|-------------|---------------------------|-------------|------------------------|
| Wan 2.2     | Strong motion, versatile  | Apache 2.0  | Best all-rounder       |
| LTX-2.5     | Native audio, 4K, multi-shot | Community | Free under $10M revenue|
| MuseTalk    | Real-time lip sync        | MIT         | Voice integration      |
| edge-tts    | Neural TTS voices         | Free        | 100+ voices            |

## Production Deployment

- Use Docker + GPU hosts (RunPod, Modal, AWS, etc.)
- Add Celery + Redis for job queues (stub in requirements)
- Auth: extend API with API keys / OAuth
- Monitoring: integrate Prometheus or simple logging

## Roadmap

- [x] Core engine & API
- [x] Voice pipeline
- [x] Gradio studio
- [ ] Full ComfyUI preset library (Higgsfield-style apps)
- [ ] Character consistency training
- [ ] Cloud deployment templates (Modal, RunPod)
- [ ] Advanced editing (region, relight, upscale)
- [ ] Real Diffusers/Wan inference integration
- [ ] Multi-shot chaining

## License

MIT — free for commercial use. Individual model weights retain their own licenses.

**Not affiliated with Higgsfield.** This is an independent open-source reimagination focused on accessibility and production quality.

---

Made for creators who want professional AI video on their terms.
