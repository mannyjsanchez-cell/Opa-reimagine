"""Gradio Studio UI - commercial-grade interface for Opa."""

import gradio as gr
from .engine import engine
from loguru import logger

def generate_video(
    prompt: str,
    mode: str,
    model: str,
    voice_text: str,
    voice_id: str,
    preset: str,
    duration: int,
    resolution: str,
    image: str = None
):
    try:
        result = engine.generate(
            prompt=prompt,
            mode=mode,
            model=model,
            image_path=image,
            voice_text=voice_text if voice_text else None,
            voice_id=voice_id,
            preset=preset if preset and preset != "none" else None,
            duration=duration,
            resolution=resolution
        )
        return result.get("video_path"), f"Success with {model} | {result.get('status')}"
    except Exception as e:
        logger.exception(e)
        return None, f"Error: {str(e)}"

with gr.Blocks(title="Opa - reimagine Studio", theme=gr.themes.Soft()) as demo:
    gr.Markdown("""
    # Opa - reimagine
    ### Commercial-grade AI Video Engine (Higgsfield reimagined)
    Open-source, self-hosted, multi-model, voice-ready.
    """)
    
    with gr.Row():
        with gr.Column(scale=1):
            prompt = gr.Textbox(label="Prompt", lines=4, placeholder="A stylish woman walks down a neon Tokyo street at night, cinematic lighting...")
            mode = gr.Dropdown(["text_to_video", "image_to_video"], value="text_to_video", label="Mode")
            model = gr.Dropdown(["wan2.2", "ltx", "comfy"], value="wan2.2", label="Model Backend")
            preset = gr.Dropdown(["none", "dolly_in", "orbit", "crane_up", "handheld", "cinematic"], value="none", label="Camera / Style Preset")
            duration = gr.Slider(1, 15, value=5, step=1, label="Duration (s)")
            resolution = gr.Dropdown(["480p", "720p", "1080p"], value="720p", label="Resolution")
            
            with gr.Accordion("Voice / Lip Sync", open=False):
                voice_text = gr.Textbox(label="Spoken text (optional)", placeholder="Hello, this is a talking character...")
                voice_id = gr.Dropdown([
                    "en-US-AriaNeural", "en-US-GuyNeural", "en-GB-SoniaNeural",
                    "zh-CN-XiaoxiaoNeural", "es-ES-ElviraNeural"
                ], value="en-US-AriaNeural")
            
            image = gr.Image(type="filepath", label="Start Image (for I2V)")
            btn = gr.Button("Generate Video", variant="primary")
        
        with gr.Column(scale=1):
            video_out = gr.Video(label="Generated Video")
            status = gr.Textbox(label="Status")
    
    btn.click(
        generate_video,
        inputs=[prompt, mode, model, voice_text, voice_id, preset, duration, resolution, image],
        outputs=[video_out, status]
    )

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860, share=False)
