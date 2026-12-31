---
title: SISCO AI Free GPU Prototype
emoji: 🎬
colorFrom: purple
colorTo: indigo
sdk: gradio
sdk_version: 5.50.0
app_file: app.py
pinned: false
---

# SISCO AI — Free GPU Prototype

Experimental text-to-video inference using the Apache-2.0 Wan2.1 T2V 1.3B Diffusers model.

## Important
- This is a prototype, not the production SISCO AI API.
- Select Hugging Face **ZeroGPU** hardware in the Space settings after the account becomes eligible.
- Free personal accounts must be in good standing, have a verified email, and be older than 30 days to host ZeroGPU Spaces.
- Free Hugging Face accounts currently receive 5 minutes of ZeroGPU usage per day. Availability and queue times are not guaranteed.
- One generation may use a substantial part or all of the daily quota.
- The current prototype supports text-to-video only, landscape 480p output, and short clips.
- Do not add paid hardware or paid inference providers. No paid fallback is configured.

## Model
Wan-AI/Wan2.1-T2V-1.3B-Diffusers (Apache-2.0).

## SISCO AI integration
The current Supabase `generate-video` function still expects the legacy Colab FastAPI job contract. Do not point `VIDEO_API_ENDPOINT` at this Gradio Space directly. A secure server-side Gradio adapter, authenticated job polling, MP4 retrieval, and storage integration must be implemented and tested before production use.
