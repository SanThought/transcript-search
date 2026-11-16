# Experiment log

Every attempt is recorded here, including failures.

## 2026-11-14 - E0: caption fetch with yt-dlp from a sandbox
- Goal: pull captions for AI Explained and Dwarkesh videos.
- Channel listing (--flat-playlist) worked.
- Per-video metadata and captions failed: "Sign in to confirm you're not a bot"; no JS runtime available.
- Result: failed. No account cookies are exported. Next: small browser-based pilot (a few videos, low request rate), then chunk, embed, retrieve.

## Open questions
- AIE: UNRESOLVED 2026-11-15. Two verified channels match "the AI Engineering channel" (@aiDotEngineer and @AIEngineeringLife); owner pick pending. See sources.md.
- AI Explained and AIE transcript route: still blocked from the sandbox; bounded browser pilot is the next idea.


## 2026-11-15 - E4: neural embedder (bge-small-en-v1.5, fastembed/ONNX, CPU)
See e4-neural-embedder.md. Chapter top-1 10/12 vs BM25 8/12 on the validated 12-query set.

## 2026-11-15 - E5: SLM answer-step feasibility (Qwen3-0.6B int4, onnxruntime-genai, CPU)
Negative result, documented in e5-slm-answer-step-feasibility.md: runs at the memory edge of the 2 GB sandbox (two OOM kills, mitigations found) and 0.6B output quality is below bar (circular reasoning or excerpt parroting). Retrieval + citations (E4) stays the product; answer step needs a bigger model than this sandbox fits, or the owners Linux machine.
