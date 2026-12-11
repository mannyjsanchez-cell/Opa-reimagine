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
# Optional: docker compose up
python -m opa.api.main
# Or launch studio: python -m opa.studio
```

Open http://localhost:8000 for API docs, or http://localhost:7860 for the Studio.

## Architecture

```
User / API / Studio
        ↓
   Opa Engine (orchestration, presets, voice)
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

## Roadmap

- [x] Core engine & API
- [x] Voice pipeline
- [x] Gradio studio
- [ ] Full ComfyUI preset library (Higgsfield-style apps)
- [ ] Character consistency training
- [ ] Cloud deployment templates (Modal, RunPod)
- [ ] Advanced editing (region, relight, upscale)

## License

MIT — free for commercial use. Individual model weights retain their own licenses.

**Not affiliated with Higgsfield.** This is an independent open-source reimagination focused on accessibility and production quality.

---

Made for creators who want professional AI video on their terms.
