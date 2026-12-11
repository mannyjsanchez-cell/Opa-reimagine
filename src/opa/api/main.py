"""FastAPI commercial-grade API for Opa video engine."""

from fastapi import FastAPI, UploadFile, File, Form, BackgroundTasks, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Optional
from loguru import logger
from pathlib import Path
from ..engine import engine
import uvicorn
import os

app = FastAPI(
    title="Opa - reimagine API",
    description="Commercial-grade AI video generation engine simulating Higgsfield workflows",
    version="0.2.0"
)

# Serve outputs
os.makedirs("outputs", exist_ok=True)
app.mount("/outputs", StaticFiles(directory="outputs"), name="outputs")

class GenerateRequest(BaseModel):
    prompt: str
    mode: str = "text_to_video"
    model: Optional[str] = "wan2.2"
    voice_text: Optional[str] = None
    voice_id: str = "en-US-AriaNeural"
    preset: Optional[str] = None
    duration: int = 5
    resolution: str = "720p"

@app.post("/v1/generate")
async def generate(req: GenerateRequest):
    """Generate video from text / image / voice."""
    try:
        result = engine.generate(
            prompt=req.prompt,
            mode=req.mode,
            model=req.model,
            voice_text=req.voice_text,
            voice_id=req.voice_id,
            preset=req.preset,
            duration=req.duration,
            resolution=req.resolution
        )
        # Make path relative for client
        if result.get("video_path"):
            result["download_url"] = f"/outputs/{Path(result['video_path']).name}"
        return result
    except Exception as e:
        logger.exception("Generation failed")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/v1/generate/image-to-video")
async def image_to_video(
    prompt: str = Form(...),
    image: UploadFile = File(...),
    model: str = Form("wan2.2"),
    voice_text: Optional[str] = Form(None),
    duration: int = Form(5)
):
    os.makedirs("uploads", exist_ok=True)
    img_path = f"uploads/{image.filename}"
    with open(img_path, "wb") as f:
        f.write(await image.read())

    result = engine.generate(
        prompt=prompt,
        mode="image_to_video",
        model=model,
        image_path=img_path,
        voice_text=voice_text,
        duration=duration
    )
    if result.get("video_path"):
        result["download_url"] = f"/outputs/{Path(result['video_path']).name}"
    return result

@app.get("/health")
def health():
    return {
        "status": "ok",
        "engine": "Opa reimagine",
        "version": "0.2.0",
        "backends": list(engine.backends.keys())
    }

@app.get("/v1/models")
def list_models():
    return {"models": list(engine.backends.keys()), "default": engine.config.get("default_model")}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
