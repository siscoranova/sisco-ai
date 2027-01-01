# SISCO AI Hugging Face ZeroGPU integration plan

## Current state

The `hf-zerogpu-prep` branch contains a Gradio prototype for Wan2.1 T2V 1.3B. It is not a production backend and must not be connected directly to the current `VIDEO_API_ENDPOINT` secret.

The active Supabase `generate-video` Edge Function (v12) currently expects a Colab-style HTTP service:
- GET root: health response with `service: "sisco-colab-gpu"` and `gpu: true`
- POST root: accepts `prompt`, `image`, `duration`, `aspect`, and `style`; returns a job ID
- GET /{job_id}: returns job status and a HTTPS `videoUrl`

The Gradio prototype instead exposes a queued prediction API (the `generate_video` API method) and returns a file result. These are different contracts.

## Required production bridge

Build a server-side adapter between Supabase and the Gradio Space. Never put a Hugging Face token or backend credential in browser JavaScript.

1. Authenticate the caller with Supabase Auth and enforce the existing server-side daily quota before submitting work.
2. Validate prompt length, supported mode, and image size/type. Do not accept arbitrary remote URLs.
3. Submit to the Gradio Space using its documented API method and poll the returned event ID. Keep the Hugging Face credential only in server-side secrets if the Space requires it.
4. Retrieve the completed MP4 from the Gradio result, enforce a maximum file size and MP4 content type, and upload it to the existing private Supabase Storage bucket `videos`.
5. Use an object path beginning with the authenticated user's UUID, e.g. `<user-uuid>/<video-uuid>.mp4`. Existing Storage policies are scoped to that folder.
6. Insert/update the user's `public.videos` record with a private-storage reference or authenticated download route. Do not store a temporary Gradio file URL as a permanent video URL.
7. Make polling owner-scoped: persist a job record with owner UUID and opaque provider job ID, and verify ownership on every status/download request. The current v12 status route forwards any supplied job ID and should not be reused unchanged for a multi-user provider bridge.
8. Return a stable application job ID to the frontend. On completion, the frontend should refresh the history and download via a signed, owner-authorized route.
9. Add integration tests for unauthenticated requests, cross-user job IDs, quota exhaustion, provider timeout/failure, invalid output, upload failure, and successful owner download.

## Free-service constraints

- No paid API, paid fallback, automatic billing, or automatic top-up.
- Wan2.1 ZeroGPU access and daily quota are best-effort prototype capacity, not a promise of unlimited production throughput.
- Do not mark the integration production-ready until a real Wan-generated MP4 completes the full authenticated app flow and passes the security tests.

## Next external prerequisite

The Hugging Face account must become eligible to host a ZeroGPU Space. Until then, the prototype can be syntax-checked in GitHub Actions, but its actual GPU execution and public Space endpoint cannot be verified.
