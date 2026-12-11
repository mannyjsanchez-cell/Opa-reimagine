"""FastAPI commercial-grade API for Opa video engine."""

from fastapi import FastAPI, UploadFile, File, Form, BackgroundTasks
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel
from typing import Optional
from loguru import logger
from ..engine import engine
import uvicorn

app = FastAPI(
    title="Opa - reimagine API",
    description="Commercial-grade AI video generation engine",
    version="0.1.0"
)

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
        return result
    except Exception as e:
        logger.exception("Generation failed")
        return JSONResponse({"error": str(e)}, status_code=500)

@app.post("/v1/generate/image-to-video")
async def image_to_video(
    prompt: str = Form(...),
    image: UploadFile = File(...),
    model: str = Form("wan2.2"),
    voice_text: Optional[str] = Form(None)
):
    # Save uploaded image
    img_path = f"uploads/{image.filename}"
    with open(img_path, "wb") as f:
        f.write(await image.read())
    
    result = engine.generate(
        prompt=prompt,
        mode="image_to_video",
        model=model,
        image_path=img_path,
        voice_text=voice_text
    )
    return result

@app.get("/health")
def health():
    return {"status": "ok", "engine": "Opa reimagine", "version": "0.1.0"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
