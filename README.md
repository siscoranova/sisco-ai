# SISCO AI

INTELLIGENCE WITHOUT LIMITS.

SISCO AI is a mobile-friendly video-creation web app using Supabase Auth and a server-side Supabase Edge Function for video generation.

## Current capabilities
- Email/password registration and sign-in, email confirmation flow, password reset
- Private signed-in workspace, video job submission and status polling
- Server-enforced maximum of three free AI generation attempts per user per UTC day
- No paid provider fallback, payment collection or automatic charges
- AI chat interface and private conversation storage (requires a configured free model endpoint)
- PWA install manifest and offline app-shell cache

## Required deployment configuration
- Supabase project URL and publishable key are configured in the static frontend.
- Supabase Edge Function `generate-video` must have its platform-provided service-role environment variables.
- Real AI video generation remains unavailable until `VIDEO_API_ENDPOINT` and `VIDEO_API_KEY` are configured to a running free GPU backend. No paid fallback is used.
- AI chat remains unavailable until `AI_CHAT_ENDPOINT`, `AI_CHAT_API_KEY`, and `AI_CHAT_MODEL` are configured to a free, compatible model endpoint. Hugging Face Inference Providers may require paid credits; do not enable billing or use a paid fallback.
- Register and verify the owner account `siscoranova@gmail.com` to activate owner dashboard visibility.

This repository currently deploys a static HTML application. A native signed Android APK/AAB requires a separate packaging and signing release.
