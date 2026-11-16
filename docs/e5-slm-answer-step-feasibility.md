# E5 (2026-11-15): SLM answer-step feasibility - negative result, documented

Goal: a small local generative model answering from E4-retrieved chunks with citations.
No paid services, careful compute. Verdict: **not viable at useful quality on this
sandbox's 2 GB RAM.** The retrieval + citation layer (E4) remains the working product.

## Setup
- Retrieval: E4 (bge-small-en-v1.5 via fastembed, cached embeddings), top-3 chunks,
  excerpts capped at 700-900 chars.
- Generator: onnx-community/Qwen3-0.6B-ONNX (cpu int4, ~460 MB) via onnxruntime-genai
  0.11.4. Chosen because it ships a CPU genai_config; onnx-community's Qwen2.5-0.5B
  and Llama-3.2-1B ONNX repos don't, so they don't load under onnxruntime-genai as-is.
- Working harness kept at src/answer_step.py.

## Mechanical findings (2 CPU cores, 2 GB sandbox)
- Model loads in ~1.4 s and generates ~12-13 tok/s (~15 s for a 200-token answer).
- Peak RSS 1.59-1.76 GB. Two of four runs were OOM-killed (exit 137):
  1. embedder session and generator session co-resident -> kill. Fix: retrieve first,
     `del` the embedder, gc, then load the generator (stages must be serialized).
  2. same structure with a 220-token budget and two queries in one process -> kill.
  A single query with ~180-token budget and 700-char excerpts fits, with ~200 MB headroom.

## Quality findings (the real blocker)
- Thinking mode (default): the whole token budget went to circular reasoning
  ("The answer should be something that aligns with the transcript excerpts...")
  and the answer never started.
- `/no_think` in the prompt was ignored (Qwen3 needs the template flag).
- Template-patched no-think (enable_thinking forced false): the model stopped
  reasoning but just echoed the top excerpt verbatim instead of answering.
- Verdict: the 0.6B class is below the quality bar for grounded answers with
  citations. Realistic candidates (1.5B-3B int4) don't fit in 2 GB alongside
  anything else (1.5B int4 weights alone ~1.1 GB plus KV cache).

## Options from here
1. Ship E4 as the product: retrieval with episode + chapter citations, no generation.
2. Run the answer step on the owner's own Linux machine (more RAM; same harness).
3. Try Qwen2.5-0.5B-Instruct (non-thinking lineage) - needs a hand-written
   genai_config; expectations low after the 0.6B result.
4. A larger sandbox. A hosted/paid LLM was not used and is not authorized.
