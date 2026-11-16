# Sources (verified 2026-11-15)

| Source | Official page | Transcript route |
|---|---|---|
| Dwarkesh | https://www.dwarkesh.com/podcast (archive: /podcast/archive) | Episode pages (e.g. /p/ryan-greenblatt) carry a full timestamped "Transcript" section as plain text. No YouTube needed. Working: scripts/fetch_dwarkesh.py. |
| AI Explained | https://www.youtube.com/@aiexplained-official | YouTube only. Channel listing works from yt-dlp; per-video captions blocked by bot wall (see experiments.md E0). |
| AIE = AI Engineer | https://www.youtube.com/@aiDotEngineer (official site https://www.ai.engineer) | YouTube (conference talks). Caption route still open; same sandbox bot wall expected. |

## AIE resolution (2026-11-15)
Asked the owner which channel "AIE" is; answer: "the AI Engineering channel".
Verified candidates:
- **AI Engineer — https://www.youtube.com/@aiDotEngineer**: the channel of ai.engineer
  (AI Engineer Summit / World's Fair). ~1.5k videos of conference talks; acronym AIE = AI Engineer.
  Matches the owner's context (Dwarkesh, AI Explained, RAG/SLM interest) and the original
  "check on all AIE YouTube channel videos" (a large backlog motivates search).
- AIEngineering — https://www.youtube.com/@AIEngineeringLife: a smaller tutorials channel
  (~260 videos, data/ML courses). Possible literal reading of the name, weaker fit.

Adopted: @aiDotEngineer, with the alternative recorded here. If the owner meant
@AIEngineeringLife, only the ingestion target changes, not the pipeline.

Plan: Dwarkesh pipeline is working (E3/E4). Next is the SLM answer step and a bounded
transcript pilot for AI Explained / AIE (a few videos, low request rate; see experiments.md E0).
