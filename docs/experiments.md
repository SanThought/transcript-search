# Experiment log

Every attempt is recorded here, including failures.

## 2026-11-14 - E0: caption fetch with yt-dlp from a sandbox
- Goal: pull captions for AI Explained and Dwarkesh videos.
- Channel listing (--flat-playlist) worked.
- Per-video metadata and captions failed: "Sign in to confirm you're not a bot"; no JS runtime available.
- Result: failed. No account cookies are exported. Next: small browser-based pilot (a few videos, low request rate), then chunk, embed, retrieve.

## Open questions
- AIE: which channel? Not assumed to be AI Explained.
- Sources to verify from official channel pages: AI Explained, Dwarkesh Patel.
