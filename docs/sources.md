# Sources (verified 2026-11-15)

| Source | Official page | Transcript route |
|---|---|---|
| Dwarkesh | https://www.dwarkesh.com/podcast (archive: /podcast/archive) | Episode pages (e.g. /p/ryan-greenblatt) carry a full timestamped "Transcript" section as plain text. No YouTube needed. Working: scripts/fetch_dwarkesh.py. |
| AI Explained | https://www.youtube.com/@aiexplained-official | YouTube only. Channel listing works from yt-dlp; per-video captions blocked by bot wall (see experiments.md E0). |
| AIE | UNRESOLVED - two verified candidates, see below | Do not ingest until the owner picks one. |

## AIE candidates (2026-11-15) - identity NOT established

Asked the owner which channel "AIE" is; answer: "the AI Engineering channel" (no link).
Two real channels match that name, so this stays open until he picks:

1. **AI Engineer** - https://www.youtube.com/@aiDotEngineer
   (official site https://www.ai.engineer, both pages fetched and title-verified).
   Conference talks from the AI Engineer Summit / World's Fair. ~1M subscribers,
   ~1,557 videos. Acronym AIE = AI Engineer. Tentative lean, by fit only (large backlog,
   same tier as his other two sources) - a hypothesis, not user evidence.
2. **AIEngineering** - https://www.youtube.com/@AIEngineeringLife
   (handle confirmed via search; described as "All About Data, ML, ML-OPS, & AI",
   run by Srivatsan Srinivasan, github.com/srivatsan88). ~75K subscribers, ~261
   tutorial-course videos. The literal reading of the name he used.

Distinguishing one-liners for the clarification question:
- "@aiDotEngineer = AI Engineer, the big conference-talk channel (ai.engineer)"
- "@AIEngineeringLife = AIEngineering, a smaller data/ML course channel"

Plan: Dwarkesh pipeline is working (E3/E4). Next is the SLM answer step. AI Explained
and AIE ingestion wait: AI Explained for the bot wall (E0), AIE for the owner's pick.
