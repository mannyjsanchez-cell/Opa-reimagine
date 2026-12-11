"""Quick start example for Opa engine."""

from src.opa.engine import engine

if __name__ == "__main__":
    result = engine.generate(
        prompt="A stylish woman walks down a Tokyo street filled with warm glowing neon and animated city signage",
        mode="text_to_video",
        model="wan2.2",
        voice_text="Welcome to the future of video creation.",
        preset="cinematic",
        duration=5
    )
    print(result)
