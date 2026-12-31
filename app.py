import os
import tempfile
import gradio as gr
import spaces

import torch
from diffusers import WanPipeline
from diffusers.utils import export_to_video

MODEL_ID = "Wan-AI/Wan2.1-T2V-1.3B-Diffusers"

# ZeroGPU requires model placement at module scope.
pipe = WanPipeline.from_pretrained(
    MODEL_ID,
    torch_dtype=torch.bfloat16,
)
pipe.to("cuda")


@spaces.GPU(duration=300)
def generate_video(prompt: str, seed: int):
    """Generate a short MP4 video from a text prompt."""
    prompt = (prompt or "").strip()
    if not prompt:
        raise gr.Error("Please enter a video prompt.")

    generator = torch.Generator(device="cuda").manual_seed(int(seed))
    result = pipe(
        prompt=prompt[:1500],
        height=480,
        width=832,
        num_frames=49,
        guidance_scale=5.0,
        num_inference_steps=20,
        generator=generator,
    )
    frames = result.frames[0]
    output_dir = tempfile.mkdtemp(prefix="sisco-ai-")
    output_path = os.path.join(output_dir, "sisco-ai-video.mp4")
    export_to_video(frames, output_path, fps=15)
    return output_path


demo = gr.Interface(
    fn=generate_video,
    inputs=[
        gr.Textbox(
            label="Describe your video",
            placeholder="A cinematic aerial shot of a futuristic city at sunset...",
            lines=4,
            max_lines=8,
        ),
        gr.Number(label="Random seed", value=42, precision=0),
    ],
    outputs=gr.Video(label="Generated video"),
    title="SISCO AI — Free GPU Prototype",
    description=(
        "Experimental text-to-video generation using Wan2.1 1.3B. "
        "Generation depends on Hugging Face ZeroGPU availability and daily quota."
    ),
    api_name="generate_video",
)

if __name__ == "__main__":
    demo.queue(max_size=1).launch()
