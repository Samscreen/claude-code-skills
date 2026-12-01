# RESEARCH RUN R32: Voice, image and video pipelines for models

For the repository rmccann-hub/claude-code-skills · Prompt version 1 · Written 1 December 2026

Paste this whole file into a new chat with Research turned on. Nothing else is needed.

## Who this is for

A public repository that is the reference other code repositories are set up, audited and kept
current against. It holds Agent Skills for Claude Code (Markdown guidance plus small scripts), the
checks that test them, and research like this. Professional developers will judge it, so it must
be current, precise and sourced. Today is 1 December 2026.

This run informs these categories: multimodal-pipelines, and the media part of model-choice.

## What this run is for

A planned module, `multimodal-pipelines`, says how code turns speech, images, documents and
video into input a model can use, and how it speaks a reply: which tools and models, local or
hosted, with their licenses, accuracy and limits. The owner's own reference document supplied
most of "What we believe", unsourced; confirm or correct each item. Choosing between local and
hosted models in general, providers' terms for text and running local model servers are R31's;
privacy law in general is R18's. Don't repeat their findings; where one has changed since, say
so.

## Rules

1. **Primary sources first:** official documentation, specifications and standards bodies, and
   each project's own release notes, changelogs and security advisories. Use secondary sources
   (respected books, well-known engineering blogs, surveys) only where no primary source covers
   the point, and label them "secondary".
2. **Cite every fact:** the URL, the exact sentence you relied on in quotation marks, and a date
   (the source's own date, otherwise the date you read it).
3. **Never guess.** Write "not found" when you can't source something. Write "contested" when good
   sources disagree, and give each side with its source.
4. **Versions:** for every product, give
   - the current stable version and its release date;
   - its end-of-support date;
   - any release due within 6 months, with the expected date and its source.

   Flag anything that reaches end of support within 12 months.
5. **"What we believe" is my current understanding and may be wrong or out of date.** Confirm or
   correct every item, each with a source. The corrections are the most valuable part of this run.
6. **Licences:** for each source, name its licence and say what an Apache-2.0 repository may do
   with it: quote briefly, paraphrase, or adapt its code examples, and with what attribution.
7. **Depth over breadth.** Finish the Priority questions fully. If you run out of room, list the
   rest under "Not covered".

## Output

Write one Markdown report. Its first three lines must be exactly:

```text
RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R32 · FORM: research-result v1
Save as: R32-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed. If you lack context, the owner will attach a file whose first line starts HANDOFF-FOR: rmccann-hub/claude-code-skills.
```

Then these sections, in this order:

1. **Summary:** at most 15 bullets a professional must know today.
2. **Corrections:** every "What we believe" item that was wrong or out of date, with the right
   fact and its source.
3. **Facts table:** `| # | Fact | Value | Source URL | Exact quote | Date |`
4. **Findings:** one section per question below, numbered to match.
5. **Tools:** `| Tool | Purpose | Current version | Released | Install or run command | Config file | Source |`
6. **Changing in the next 12 months:** deprecations, end-of-support dates, announced breaking
   changes.
7. **Common mistakes,** including those AI coding assistants make in this area, with sources.
8. **Sources and licences:** `| Source | Licence | Quote? | Paraphrase? | Adapt code? | Attribution |`
9. **Not found, contested, not covered.**

## What we believe (confirm or correct each)

- faster-whisper and whisper.cpp run Whisper offline at low latency, and NVIDIA's Parakeet is an
  alternative; faster-whisper runs well with `device="auto"` and `compute_type="int8"`.
- Qwen2.5-VL, Llama 3.2 Vision, InternVL3 and SmolVLM are the open vision models to use, for
  locating objects, reading diagrams and screenshots, and OCR.
- PaddleOCR and Docling extract tables, formulas and layout from documents accurately.
- Sampling a frame every N seconds, by frame index divided by the frames-per-second the file
  reports, gives each frame's true timestamp.
- MoviePy extracts a video's audio with `VideoFileClip(path).audio.write_audiofile(...)`, though
  MoviePy 2.0 removed the `moviepy.editor` import.
- Kokoro, Piper, XTTS-v2 and MeloTTS are local text-to-speech options for natural speech.
- The SpeechRecognition package's `recognize_google` sends audio to Google; it isn't local.
- A multimodal agent works best split into perception, reasoning and action: transcribe and
  describe first, then let a language model decide, then answer in text or speech.

## Questions

### Priority

1. **Speech to text:** For faster-whisper, whisper.cpp, OpenAI's Whisper models (large-v3,
   turbo), NVIDIA's Parakeet and Canary, and the main hosted transcription APIs: current version
   and date, license, word error rate on a named public benchmark (such as the Open ASR
   Leaderboard) with its date, speed on stated hardware, languages, word timestamps, and speaker
   diarization (pyannote and its license terms). Say which run entirely offline.
2. **Images and documents for a model:** For open vision-language models (Qwen-VL, Llama
   vision, InternVL, Gemma, SmolVLM) and the hosted ones (Claude, GPT, Gemini): current versions,
   licenses, the image sizes and counts each accepts, how images are counted in tokens, and
   scores on a named benchmark. For document tools (PaddleOCR, Docling, Tesseract, marker and
   others in wide use): versions, licenses, and measured accuracy on tables and layout
   (OmniDocBench or similar), with dates.
3. **Video:** How to sample frames and extract audio correctly with ffmpeg, PyAV and OpenCV: the
   exact commands and calls, scene-change detection, and timestamps on variable-frame-rate video,
   where frame index divided by frame rate goes wrong. MoviePy 2's current API and version.
   Which hosted models take video directly, at what frame rate, and how it is counted in tokens.
4. **Text to speech:** For Kokoro, Piper, XTTS-v2, MeloTTS, F5-TTS and the main hosted voices:
   version, license (XTTS-v2's Coqui Public Model License and Coqui's shutdown), whether
   commercial use is allowed, latency, and voice cloning. Quote any provider's rules on cloning
   a real person's voice.

### Standard

5. **Real-time voice agents:** Published latency budgets for a spoken turn, voice activity
   detection (Silero VAD), streaming transcription, interrupting the agent, and the frameworks
   in use (Pipecat, LiveKit Agents, OpenAI's Realtime API and others), with versions.
6. **Media and privacy:** What the main hosted APIs keep of uploaded audio, images and video, and
   whether it trains models, quoted and dated where it differs from their text terms. Which laws
   treat a voiceprint or a face as biometric data (Illinois BIPA, the GDPR's special categories),
   quoted, and what that means for transcribing or describing people.
7. **Common mistakes,** including those AI coding assistants make here: removed APIs such as
   `moviepy.editor`, a "local" pipeline that calls a cloud service, timestamps that drift on
   variable-frame-rate video, models or voices whose license forbids commercial use, and images
   resized past a model's limit, with sources.
