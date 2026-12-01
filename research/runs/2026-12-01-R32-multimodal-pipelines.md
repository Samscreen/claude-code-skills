# Verification: R32 (2026-12-01)

Checked by the receiving session on 2026-12-01. R32 changes no shipped file: no skill mentions
its tools, and FFmpeg appears only as a git example. It feeds the planned
`multimodal-pipelines`, whose facts are checked when it's built (`research/README.md`). Its
central primary quotes were checked now, to judge how far it can be relied on.

| Claim | Status | Checked against |
|---|---|---|
| OpenAI removes `whisper-1` and the `gpt-4o` transcription models on 26 February 2027, for `gpt-transcribe` or `gpt-live-transcribe` | verified, from the deprecations table: notified 26 August 2026, removal 26 February 2027 | [Deprecations](https://developers.openai.com/api/docs/deprecations) |
| Claude takes images up to 8000×8000 px, with a stricter limit above 20 images | verified; the page says "for each image", not R32's "per image" | [Vision](https://platform.claude.com/docs/en/build-with-claude/vision) |
| OpenAI rejects images above 30,000 patches after resizing | verified | [Image cost calculator](https://developers.openai.com/api/docs/guides/image-cost-calculator) |
| Gemini samples video at 1 frame per second; 258 or 66 tokens a frame, 32 a second of audio | verified | [Video understanding](https://ai.google.dev/gemini-api/docs/generate-content/video-understanding) |
| PaddleOCR-VL-1.6 leads OmniDocBench v1.6 at 96.34 | **contradicted:** the README's table has at least seven models above it, Sangfor-OCR first at 97.12, and the benchmark moved to v1.7 on 2026-04-30. PaddleOCR-VL-1.6's own row, 96.34, is right | [OmniDocBench README](https://raw.githubusercontent.com/opendatalab/OmniDocBench/main/README.md) |
| MoviePy 2.0 removed `moviepy.editor` | verified | [Updating to v2](https://raw.githubusercontent.com/Zulko/moviepy/master/docs/getting_started/updating_to_v2.rst) |
| PyAV's `frame.time` is the presentation time in seconds | verified | [PyAV frame](https://pyav.basswood.io/docs/stable/api/frame.html) |
| F5-TTS's code is MIT, its pretrained weights CC-BY-NC | verified | [F5-TTS README](https://raw.githubusercontent.com/SWivid/F5-TTS/main/README.md) |
| pyannote's `speaker-diarization-community-1` is CC-BY-4.0 | verified | [Model card](https://huggingface.co/pyannote-community/speaker-diarization-community-1/raw/main/README.md) |
| Illinois BIPA names voiceprints and face geometry as biometric identifiers | not checked: the statute's page failed certificate verification from this session | — |
| XTTS-v2's license, Piper's move to GPL-3.0, and the Open ASR Leaderboard's scores | not checked: secondary sources only | checked when the module is built |
| Everything else in the report | not yet checked | checked when `multimodal-pipelines` is built |

---

RESULT-FOR: rmccann-hub/claude-code-skills · RUN: R32 · FORM: research-result v1
Save as: R32-RESULT.md
Receiving session: this is research the repository owner asked for. Check each claim against the source it cites before relying on it. File the report under research/runs/, update the Facts section of each module it names, and list what changed. If you lack context, the owner will attach a file whose first line starts HANDOFF-FOR: rmccann-hub/claude-code-skills.

# R32: Voice, image and video pipelines for models

Most of the owner's "What we believe" list is now out of date. Four of the eight items need correcting before the `multimodal-pipelines` module ships:

- XTTS-v2 and F5-TTS cannot be used commercially.\[1\]\[2\]\[3\]
- Piper is now GPL-3.0.\[4\]
- Frame index ÷ fps gives wrong timestamps on variable-frame-rate video.\[5\]
- Qwen2.5-VL has been succeeded by Qwen3-VL.\[6\]

Two further changes hit any hosted pipeline:

- OpenAI's `whisper-1` and its gpt-4o transcription models shut down on 26 February 2027.\[7\]
- Since 2 November 2026 the Open ASR Leaderboard's scores can no longer be compared with model-card numbers.\[8\]

Research date: 30 November 2026 (brief dated 1 December 2026). "Secondary" marks sources that are not the project's or vendor's own.

## 1. Summary

1. **faster-whisper has not had a release in 13 months.** The latest is 1.2.1 (31 Oct 2025).\[9\] whisper.cpp is active: v1.9.6 came out on 23 Nov 2026.\[10\] Both run fully offline once the model weights are downloaded.
2. **Whisper is no longer the accuracy leader among open speech-to-text models.**
   - On the Open ASR Leaderboard v1.17.0 (26 Nov 2026, secondary report): Whisper large-v3 scores 8.24% WER and large-v3-turbo 8.75%.\[8\]
   - NVIDIA Parakeet TDT 0.6B v3 scores 7.04% at RTFx 6,322, and Canary-Qwen-2.5B scores 6.92%.\[8\]
   - More than twenty open models beat Whisper large-v3 on English.\[8\]
3. **The leaderboard changed its scoring on 2 Nov 2026 by removing LibriSpeech.** Every score went up. Do not compare a 2025 model-card WER with a current leaderboard WER.\[8\]
4. **OpenAI is retiring its transcription models.** OpenAI notified developers on 26 Aug 2026 that `whisper-1`, `gpt-4o-transcribe`, `gpt-4o-mini-transcribe` and `gpt-4o-transcribe-diarize` are deprecated, with removal on **26 Feb 2027**. The replacements are `gpt-transcribe` and `gpt-live-transcribe`.\[7\]\[11\] This is inside the 12-month window.
5. **pyannote's current open diarization pipeline is `speaker-diarization-community-1`, under CC-BY-4.0.** Commercial use is allowed with attribution.\[12\]\[13\]\[14\] It runs offline, but downloading it requires accepting a gated form on Hugging Face.\[15\]\[16\]
6. **XTTS-v2 cannot be used commercially, and no one can sell you a licence.** Its weights are under the Coqui Public Model License, which "allows only non-commercial use of a machine learning model and its outputs". Coqui shut down in January 2024: co-founder Josh Meyer announced "Coqui is shutting down" on X on 3 Jan 2024.
7. **F5-TTS's MIT badge covers only its code.** The pretrained weights are CC-BY-NC because they were trained on the Emilia dataset.\[3\]\[17\]
8. **Piper moved to OHF-Voice/piper1-gpl and is now GPL-3.0.** The old rhasspy/piper repository (MIT) was archived on 6 Oct 2025. The current release is v1.8.0 (4 Sep 2026), and each voice carries its own licence.\[4\]\[18\]\[19\]
9. **Kokoro-82M is Apache-2.0 and safe to use commercially, but it does not clone voices.** The current model is v1.0 (27 Jan 2025).\[20\]\[21\]
10. **Each hosted provider counts image tokens differently.**
    - Claude: 28×28-px patches. The standard tier caps at 1,568 tokens with a 1,568-px long edge. Claude Opus 4.7 and later cap at 4,784 tokens with a 2,576-px long edge.\[22\]\[23\]
    - OpenAI: 32×32-px patches multiplied by 1.2. The "high" detail level caps at 2,500 patches, and images over 30,000 patches are rejected.\[24\]\[25\]\[26\]
    - Gemini: 258 tokens per image or video frame by default, or 66 at low media resolution.\[27\]
11. **Gemini is the only main hosted model in this run that takes video directly.** By default it samples 1 frame per second and adds 32 tokens per second of audio.\[27\] Google's pages disagree on whether the default totals about 100 or about 300 tokens per second (see section 9).\[28\]\[29\]
12. **On OmniDocBench v1.6, PaddleOCR-VL-1.6 (0.9B) leads.** It scores 96.34 overall with table TEDS 94.76. MinerU's pipeline scores 86.47 and Marker 78.44 (table TEDS 65.77).\[30\] PaddleOCR 3.7.0 (11 Jun 2026, Apache-2.0) is current.\[31\]
13. **Frame index ÷ fps is the wrong way to timestamp video.** Use each frame's presentation timestamp (PTS × time_base; `frame.time` in PyAV).\[32\]\[33\] OpenCV's `CAP_PROP_POS_MSEC` is truncated to milliseconds, and PySceneDetect 0.7 (May 2026) treats frame numbers on VFR video as approximate.\[5\]
14. **MoviePy 2.x removed `moviepy.editor` and renamed `subclip` to `subclipped`.**\[34\]\[35\]\[36\] The latest release is 2.2.1 (21 May 2025), and Snyk classes its maintenance as "Inactive".\[37\]\[38\]
15. **Illinois BIPA defines "voiceprint" and "scan of hand or face geometry" as biometric identifiers.** Photographs are excluded.\[39\] Diarization embeddings and face recognition can therefore fall under BIPA, while plain transcription or captioning of a photo is a different case (see section 4.6).

## 2. Corrections

| # | What we believed | Status | Correct fact | Source |
|---|---|---|---|---|
| C1 | faster-whisper and whisper.cpp run Whisper offline at low latency; Parakeet is an alternative; `device="auto"`, `compute_type="int8"` | **Partly out of date** | (a) faster-whisper's last release is 1.2.1 of 31 Oct 2025; whisper.cpp is at v1.9.6 (23 Nov 2026).\[10\]\[40\] (b) Whisper large-v3 is no longer competitive on English accuracy: on the Open ASR Leaderboard it trails Parakeet TDT v3 and many others.\[8\] Parakeet is the faster *and* more accurate choice for its 25 European languages, and Whisper keeps the edge on language breadth. (c) The README confirms 8-bit quantization on CPU and GPU;\[40\] the exact `device="auto"` default was **not verified** in this run. | libraries.io/pypi/faster-whisper; github.com/ggml-org/whisper.cpp; thinkscribe.ai (secondary) |
| C2 | Qwen2.5-VL, Llama 3.2 Vision, InternVL3, SmolVLM are the open vision models to use | **Out of date (partly verified)** | Qwen3-VL has superseded Qwen2.5-VL: Qwen3-VL-235B-A22B-Instruct appears in Jan 2026 document-parsing comparisons.\[6\] For OCR and document layout, specialised small models (PaddleOCR-VL-1.6, 0.9B; MinerU2.5-Pro, 1.2B) beat general VLMs on OmniDocBench.\[30\] Current versions of Llama vision, InternVL, Gemma and SmolVLM: **not found** in this run. | arxiv.org/pdf/2601.21957; github.com/opendatalab/OmniDocBench |
| C3 | PaddleOCR and Docling extract tables, formulas and layout accurately | **Confirmed for PaddleOCR; Docling unmeasured here** | PaddleOCR-VL-1.6 scores 96.34 overall and 94.76 table TEDS on OmniDocBench v1.6. Docling appears in the OmniDocBench model list (docling-layout-heron), but its end-to-end score was **not found** in this run.\[30\] | github.com/opendatalab/OmniDocBench |
| C4 | Frame index ÷ reported fps gives each frame's true timestamp | **Wrong** | This only holds for constant-frame-rate video with no start offset. Use the PTS in the stream's time_base. PyAV: "`time`: The presentation time in seconds for this frame." PySceneDetect 0.7: "FrameTimecode.frame_num is now approximate for VFR video (based on PTS-derived time)".\[5\]\[32\] | pyav.basswood.io/docs/stable/api/frame.html; github.com/Breakthrough/PySceneDetect/discussions/549 |
| C5 | MoviePy extracts audio with `VideoFileClip(path).audio.write_audiofile(...)`; 2.0 removed `moviepy.editor` | **Confirmed, with additions** | The `moviepy.editor` removal is confirmed. Also: `.subclip()` became `.subclipped()`; effects moved from clip methods to `with_effects()`;\[34\]\[35\]\[41\] current version 2.2.1 (21 May 2025).\[37\] That `.audio.write_audiofile` still works in 2.x is **not verified** in this run. | zulko.github.io/moviepy/getting_started/updating_to_v2.html; pypi.org/project/moviepy/2.2.1 |
| C6 | Kokoro, Piper, XTTS-v2 and MeloTTS are local TTS options | **Licence-critical correction** | All four run locally, but: XTTS-v2 is **non-commercial only** (CPML), and Coqui has shut down.\[42\]\[43\] Piper is now **GPL-3.0**, with per-voice licences. MeloTTS is MIT but unmaintained since Dec 2024 (secondary). Kokoro is Apache-2.0.\[2\]\[4\]\[18\]\[21\]\[44\]\[45\] | see section 4.4 |
| C7 | `recognize_google` in SpeechRecognition sends audio to Google | **Not verified** | No source was gathered in this run; see section 9. | — |
| C8 | Perception → reasoning → action is the best split | **Not confirmed; contested by design trends** | No primary source states this as best practice. Counter-evidence: hosted models now ingest video and audio natively (Gemini's "agentic video understanding"), and OpenAI offers speech-to-speech realtime models, so the cascade is one design option, not the default.\[29\] | ai.google.dev/gemini-api/docs/generate-content/video-understanding |

## 3. Facts table

| # | Fact | Value | Source URL | Exact quote | Date |
|---|---|---|---|---|---|
| F1 | faster-whisper latest | 1.2.1 | https://libraries.io/pypi/faster-whisper | "**1.2.1**: Oct 31, 2025"\[40\] | read 30 Nov 2026 |
| F2 | faster-whisper speed claim | up to 4× openai/whisper | https://libraries.io/pypi/faster-whisper | "This implementation is up to 4 times faster than openai/whisper for the same accuracy while using less memory."\[40\] | read 30 Nov 2026 |
| F3 | whisper.cpp latest | v1.9.6 | https://github.com/ggml-org/whisper.cpp | "v1.9.6 Latest Nov 23, 2026"\[10\] | 23 Nov 2026 |
| F4 | Open ASR Leaderboard version and scoring change | v1.17.0; LibriSpeech dropped 2 Nov 2026 (secondary) | https://thinkscribe.ai/en/blog/open-speech-recognition-models-2026 | "On 2 November 2026 the two LibriSpeech audiobook sets, the easiest in the list, were removed from the average."\[8\] | updated 29 Nov 2026 |
| F5 | Whisper large-v3 / turbo WER | 8.24 / 8.75 | same | "Whisper large-v3 \| OpenAI \| 1.55B \| 8.24 \| 471 \| MIT"\[8\] | 26 Nov 2026 leaderboard |
| F6 | Parakeet TDT 0.6B v3 | 7.04% WER, RTFx 6,322, CC-BY-4.0 | same | "Parakeet TDT 0.6B v3 \| NVIDIA \| 0.6B \| 7.04 \| 6,322 \| CC-BY-4.0"\[8\] | 26 Nov 2026 |
| F7 | Canary-Qwen 2.5B | 6.92% WER, CC-BY-4.0; English-only | same; https://arxiv.org/pdf/2603.08397 | "Canary-Qwen and Parakeet are English-only models" (refers to Parakeet 0.6B v2)\[8\]\[46\] | Mar 2026 (arXiv) |
| F8 | Parakeet v3 / Canary-1B-v2 on the old leaderboard scoring | 6.32 / 7.15 avg WER | https://arxiv.org/pdf/2509.14128 | "Parakeet-TDT-0.6B-v3 attains the highest throughput among all systems (RTFx = 3332.74) while maintaining a low average WER of 6.32%"\[47\] | Sep 2025 |
| F9 | OpenAI transcription deprecation | removal 26 Feb 2027 | https://developers.openai.com/api/docs/deprecations | "On August 26, 2026, we notified developers using whisper-1, gpt-4o-transcribe, gpt-4o-mini-transcribe, and gpt-4o-transcribe-diarize of their deprecation and removal from the API on February 26, 2027."\[7\] | 26 Aug 2026 |
| F10 | Best closed ASR scores (secondary) | yoob-asr-pro-v1 4.47; ElevenLabs Scribe v2 5.93; gpt-transcribe 6.80 | thinkscribe.ai (as F4) | "OpenAI's closed gpt-transcribe scored 6.80% when we last read its row, on 9 November"\[8\] | 29 Nov 2026 |
| F11 | pyannote community-1 licence | CC-BY-4.0 | https://huggingface.co/pyannote-community/speaker-diarization-community-1/blob/main/README.md | "This pipeline is released under the CC-BY-4.0 license and will always remain freely accessible."\[12\]\[15\] | read 30 Nov 2026 |
| F12 | pyannote.audio 4.0.0 | 29 Sep 2025 (secondary) | https://www.reviewramble.com/models/pyannote-community-1 | "GitHub: pyannote/pyannote-audio releases (4.0.0, 29 September 2025)"\[16\] | read 30 Nov 2026 |
| F13 | Claude image limits | 8000×8000 px; 100 or 600 per request | https://platform.claude.com/docs/en/build-with-claude/vision | "The maximum dimensions per image are 8000x8000 px." / "100 per request on the API, for models with a 200k-token context window." / "600 per request on the API, for all other models."\[48\] | read 30 Nov 2026 |
| F14 | Claude image tokens | ⌈w/28⌉×⌈h/28⌉; 1,568 or 4,784 cap | same | "An image, therefore, costs ⌈width / 28⌉ × ⌈height / 28⌉ visual tokens." / "High-resolution \| Claude 4.7 and later models \| 2,576 px \| 4,784"\[22\] | read 30 Nov 2026 |
| F15 | Claude many-image rule | stricter limit above 20 images | same | "If a single API request contains more than 20 images, a stricter per-image dimension limit applies."\[49\] | read 30 Nov 2026 |
| F16 | OpenAI image tokens | 32-px patches; high = 2048×2048 and 2,500 patches | https://developers.openai.com/api/docs/guides/images-vision | "Some models tokenize images by covering them with 32px x 32px patches." / "high fits within 2048 × 2048 pixels and 2,500 patches."\[25\] | read 30 Nov 2026 |
| F17 | OpenAI patch rejection | >30,000 patches rejected | https://developers.openai.com/api/docs/guides/image-cost-calculator | "The API rejects images above 30,000 patches after resizing."\[24\] | read 30 Nov 2026 |
| F18 | OpenAI 1024² example | 1,229 tokens (1,024 patches × 1.2) | same | "**32 × 32 patches**: 32 × 32 = 1,024 … **Token multiplier**: 1.2×"\[24\] | read 30 Nov 2026 |
| F19 | Gemini video sampling | 1 FPS default | https://ai.google.dev/gemini-api/docs/generate-content/video-understanding | "For visual descriptions, the model samples the video at a rate of 1 frame per second (FPS)."\[27\] | read 30 Nov 2026 |
| F20 | Gemini video tokens | 258 or 66 per frame; 32/s audio | same | "If media_resolution is set to low, frames are tokenized at 66 tokens per frame. Otherwise, frames are tokenized at 258 tokens per frame. Audio: 32 tokens per second."\[27\] | read 30 Nov 2026 |
| F21 | OmniDocBench v1.6 leader | PaddleOCR-VL-1.6: 96.34 overall, 94.76 table TEDS | https://github.com/opendatalab/OmniDocBench | "PaddleOCR-VL-1.6 \| Specialized VLMs \| 0.9B \| 96.34 \| 0.0326 \| 97.5304 \| 94.7619"\[30\] | read 30 Nov 2026 |
| F22 | Marker / MinerU pipeline on OmniDocBench | 78.44 / 86.47 | same | "Marker \| Pipeline Tools \| - \| 78.44 \| 0.157 \| 85.24 \| 65.77"\[30\] | read 30 Nov 2026 |
| F23 | PaddleOCR latest | 3.7.0 (11 Jun 2026) | https://github.com/PaddlePaddle/PaddleOCR/blob/main/README.md | "2026.06.11: Release of PaddleOCR 3.7.0"\[50\] | 11 Jun 2026 |
| F24 | PaddleOCR 2.x → 3.x break | API incompatible | https://raw.githubusercontent.com/PaddlePaddle/PaddleOCR/main/docs/index.en.md | "Old code written based on PaddleOCR 2.x is likely incompatible with PaddleOCR 3.x"\[51\] | read 30 Nov 2026 |
| F25 | Docling licence | MIT | https://pypi.org/project/docling/2.26.0/ | "MIT License (MIT)"\[52\] | read 30 Nov 2026 |
| F26 | Docling latest (secondary, unofficial site) | 2.151.1, 19 Nov 2026 | https://docling.org/ | "2.151.1 latest version, released 19 Nov 2026"\[53\] | read 30 Nov 2026 |
| F27 | MoviePy latest | 2.2.1 | https://pypi.org/project/moviepy/2.2.1/ | "moviepy-2.2.1-py3-none-any.whl 129.9 kB May 21, 2025"\[37\] | 21 May 2025 |
| F28 | moviepy.editor removed | yes | https://github.com/Zulko/moviepy/blob/master/docs/getting_started/updating_to_v2.rst | "With version 2.0, the moviepy.editor namespace no longer exists."\[34\] | read 30 Nov 2026 |
| F29 | PyAV frame time | `frame.time` = PTS in seconds | https://pyav.basswood.io/docs/stable/api/frame.html | "**time**: The presentation time in seconds for this frame."\[32\] | PyAV 18.1.0 docs |
| F30 | PySceneDetect 0.7 VFR | VFR handled; OpenCV ms-truncated | https://github.com/Breakthrough/PySceneDetect/discussions/549 | "VFR videos are handled correctly by the OpenCV and PyAV backends" / "OpenCV uses millisecond-truncated CAP_PROP_POS_MSEC"\[5\] | 3 May 2026 |
| F31 | XTTS-v2 licence | CPML non-commercial | https://www.cartesia.ai/learn/open-source-tts (secondary, quoting the licence) | "This license allows only non-commercial use of a machine learning model and its outputs."\[1\] | read 30 Nov 2026 |
| F32 | F5-TTS weights | CC-BY-NC | https://github.com/swivid/f5-tts | "The pre-trained models are licensed under the CC-BY-NC license due to the training data Emilia, which is an in-the-wild dataset."\[17\] | read 30 Nov 2026 |
| F33 | Kokoro licence and version | Apache-2.0; v1.0 27 Jan 2025 | https://huggingface.co/hexgrad/Kokoro-82M/blob/4d240409f7eed58ba22a40e921be104b0ef9f958/README.md | "v1.0 \| 2025 Jan 27 \| Few hundred hrs"\[20\] | 27 Jan 2025 |
| F34 | Piper move and licence (secondary) | GPL-3.0; v1.8.0 4 Sep 2026 | https://localaimaster.com/blog/piper-tts-setup-guide | "The current, maintained project is OHF-Voice/piper1-gpl (latest v1.8.0, published September 4, 2026)."\[4\] | checked 15 Sep 2026 |
| F35 | BIPA biometric identifier | voiceprint, face geometry | https://www.ilga.gov/Legislation/ILCS/Articles?ActID=3004&ChapterID=57&Print=True | "\"Biometric identifier\" means a retina or iris scan, fingerprint, voiceprint, or scan of hand or face geometry."\[39\] | read 30 Nov 2026 |
| F36 | ElevenLabs cloning rule (secondary copy) | consent required | https://ai.info/policies/elevenlabs/prohibited-use-policy | "Cloning, synthesizing, or impersonating the voice, identity, or likeness of any living individual without their explicit and informed consent or other valid authorization…"\[54\] | policy dated 9 Oct 2026 |
| F37 | OpenAI usage policy on voice | consent required | https://openai.com/policies/usage-policies/ | "use of someone's likeness, including their photorealistic image or voice, without their consent in ways that could confuse authenticity"\[55\] | effective 20 Nov 2026 |
| F38 | OpenAI custom voice consent phrase | scripted consent recording | https://developers.openai.com/api/docs/guides/custom-voices | "I am the owner of this voice and I consent to OpenAI using this voice to create a synthetic voice model."\[56\] | read 30 Nov 2026 |
| F39 | Azure personal voice consent | recorded statement required | https://learn.microsoft.com/azure/ai-services/speech-service/personal-voice-create-consent | "With the personal voice feature, you must get explicit consent from the voice talent to create each voice."\[57\] | read 30 Nov 2026 |

## 4. Findings

### 4.1 Speech to text (Priority 1)

**Versions and licences**

| Engine / model | Current version (date) | Licence | Offline? | Notes |
|---|---|---|---|---|
| faster-whisper | 1.2.1 (31 Oct 2025) | MIT | Yes, after the model download | CTranslate2 backend. Its own engine, CTranslate2, was reported at 4.9.1 on 22 Nov 2026 (secondary, eurokommerz.at).\[9\] |
| whisper.cpp | v1.9.6 (23 Nov 2026) | MIT (end-of-support date not published) | Yes | Changelog includes "server : handle missing language id when VAD removes all audio", so it has built-in VAD.\[58\] |
| Whisper large-v3 / large-v3-turbo | weights unchanged since 2023 / 2024 | MIT | Yes | WER 8.24 / 8.75 on leaderboard v1.17.0 (secondary). |
| Parakeet TDT 0.6B v3 | 2025 | CC-BY-4.0 | Yes | 25 European languages; RTFx 6,322; WER 7.04 (secondary). |
| Canary-Qwen 2.5B | Jun 2025 | CC-BY-4.0 | Yes | English-only; WER 6.92 on the current scoring (secondary), 5.63 on the old scoring. |
| Canary-1B-v2 | Sep 2025 | CC-BY-4.0 | Yes | 25 European languages; 7.15 avg WER on the old scoring. |
| OpenAI whisper-1, gpt-4o-transcribe, gpt-4o-mini-transcribe, gpt-4o-transcribe-diarize | **deprecated** | proprietary | No | Removal 26 Feb 2027; migrate to gpt-transcribe / gpt-live-transcribe.\[11\] |

**Reading the benchmark.** The Open ASR Leaderboard is the standard named benchmark. ThinkScribe's survey (secondary) dates its snapshot to 26 November 2026, leaderboard version 1.17.0. The English average now covers nine sets, two of them private. LibriSpeech was dropped on 2 Nov 2026, and URGENT24 (noisy and reverberant speech) was added on 9 Oct 2026. As the same source puts it, "A number from a 2025 model card … is not comparable with the current leaderboard." Its example: Qwen3-ASR 1.7B scored 4.31%, then 5.40%, then 6.15% across successive scorings.\[8\]

**Speed.** RTFx is "how many seconds of audio a model transcribes per second on a data-centre GPU. It is a relative speed measure, not what you will see on a laptop" (secondary, same source).\[8\] We found no laptop- or CPU-specific speed figure from a primary source.

**Hosted APIs (WER, secondary).**

| Model | Open ASR WER |
|---|---|
| yoob-asr-pro-v1 | 4.47% |
| Zoom scribe_v2.1_pro | 4.87% |
| Otter speech-v3.1 | 5.21% |
| Azure (September model) | 5.50% |
| ElevenLabs Scribe v2 | 5.93% |
| OpenAI gpt-transcribe | 6.80% (as of 9 Nov) |

Not found: per-provider pricing, languages, word-timestamp support and data retention.

**Word timestamps.** Not verified from primary sources in this run for any engine. Leave the module's word-timestamp claims marked "unverified".

**Diarization.**
- `pyannote/speaker-diarization-community-1` is under CC-BY-4.0, so commercial use is allowed with attribution.\[12\]\[14\]
- Its Hugging Face gate collects your company and use case, and you need an access token (`Pipeline.from_pretrained(..., token=...)`).\[12\]\[15\]
- It ingests "mono audio sampled at 16kHz", and stereo is downmixed.\[13\]\[59\]
- It requires pyannote.audio 4.x; 4.0.0 was released 29 Sep 2025 (secondary).\[16\]
- Newer open models combine transcription and speaker labels in one pass, for example MOSS-Transcribe-Diarize (Apache-2.0, 6.91 WER, secondary).\[8\]

**Fully offline.** faster-whisper, whisper.cpp, Whisper, Parakeet, Canary and pyannote community-1 all run offline after a one-time weight download.\[16\]\[60\] pyannote's download needs a Hugging Face token. The hosted APIs do not run offline.

### 4.2 Images and documents (Priority 2)

**Hosted models**

| Provider | Max image | Images per request | Token rule |
|---|---|---|---|
| Claude | 8000×8000 px (stricter above 20 images) | 100 (200k-context models) / 600 (others) | ⌈w/28⌉×⌈h/28⌉. Standard tier: long edge 1,568 px, 1,568 tokens. High-res tier (Opus 4.7+, Sonnet 5 and others): 2,576 px, 4,784 tokens. A 1920×1080 image costs 1,560 tokens on standard and 2,691 on high-res.\[48\] |
| OpenAI | 65,535×65,535 px; rejected above 30,000 patches after resizing\[24\] | not found | 32-px patches × 1.2 (1024×1024 → 1,229 tokens). "high" fits within 2048×2048 and 2,500 patches. Older GPT-4o-era models use the 85 + 170-per-512-px-tile rule (secondary).\[25\]\[26\]\[61\] |
| Gemini | not found | not found | 258 tokens per image or frame by default, 66 at low `media_resolution`. Gemini 3 sets a per-image token maximum.\[27\]\[28\] |

The Claude size limit for more than 20 images is **contested**:
- Older copies of the docs (secondary) say the limit is 2000×2000 px.\[62\]\[63\]
- The current page says only "a stricter per-image dimension limit applies".\[49\]
- One secondary source quotes the current docs as advising that images be resized so "neither dimension exceeds 3,000 px, or keep the request to 20 or fewer".\[22\]\[64\]

Treat 2000 px as the safe ceiling.

An older Claude rule of thumb, "tokens ≈ width×height/750", still circulates (secondary).\[62\]\[65\] It is superseded by the 28-px patch formula.\[22\]

Secondary sources report that OpenAI's GPT-5.6 models have "no patch-budget limit for the detail settings original and auto", and that `auto` is the default. On those models, leaving `detail` unset makes a 4K screenshot cost 9,792 tokens instead of 2,765 at `high`.\[66\] **Always set `detail` explicitly.**

**Open VLMs.** Qwen3-VL (for example 235B-A22B-Instruct) is current in 2026 papers. On OmniDocBench v1.5 it scores 89.15 overall, below the 0.9B PaddleOCR-VL-1.5 at 94.50 (arXiv 2601.21957, Jan 2026).\[6\] We did not find current versions, licences, image limits or benchmark scores for Llama vision, InternVL, Gemma or SmolVLM (section 9).

**Document tools (OmniDocBench v1.6, maintainers' README, read 30 Nov 2026)**

| Tool | Version | Licence | Overall | Table TEDS |
|---|---|---|---|---|
| PaddleOCR-VL-1.6 (in PaddleOCR 3.7.0) | 28 May 2026 model; 3.7.0 package 11 Jun 2026 | Apache-2.0 (secondary: paddleocr.dev)\[31\]\[67\] | 96.34 | 94.76\[30\] |
| MinerU2.5-Pro | — | not found | 95.75 | 93.42\[30\] |
| MinerU pipeline | — | not found | 86.47 | 81.88\[30\] |
| Marker | — | not found | 78.44 | 65.77\[30\] |
| Docling | 2.151.1, 19 Nov 2026 (secondary) | MIT; models carry their own licences\[53\]\[68\] | not found | not found |
| Tesseract | not covered | — | — | — |

A caution on vendor-run scores:
- OmniDocBench and MinerU both come from OpenDataLab.\[69\]
- Real5-OmniDocBench comes from the PaddleOCR team.\[69\]

PaddleOCR's lead on the second is self-reported (secondary: invoicedataextraction.com).

### 4.3 Video (Priority 3)

**Timestamps.** The correct timestamp for a frame is its presentation timestamp: `pts × time_base`.\[33\] In PyAV:

```python
import av
with av.open(path) as c:
    s = c.streams.video[0]
    for frame in c.decode(s):
        t = frame.time          # seconds, = frame.pts * frame.time_base
```

PyAV documents `pts` as "The presentation timestamp in time_base units for this frame" and `time` as "The presentation time in seconds for this frame".\[32\]

Index ÷ fps goes wrong in three cases:
1. Variable-frame-rate files, such as phone recordings and screen captures.
2. Streams whose first PTS is not 0.
3. Files with dropped or duplicated frames.

On OpenCV, `CAP_PROP_POS_MSEC` gives a millisecond-truncated position (PySceneDetect 0.7 notes).\[5\] OpenCV frame-number seeking (`CAP_PROP_POS_FRAMES`) on VFR video can land on the wrong frame. A public Hugging Face test script (secondary) concludes "ffmpeg correctly handles VFR video timestamps while OpenCV does not."\[70\]

**Scene-change detection.** PySceneDetect v0.7 (3 May 2026) has these changes:
- "VFR videos are handled correctly by the OpenCV and PyAV backends."\[5\]
- "All backends (PyAV, OpenCV, MoviePy) now return PTS-backed timestamps."\[5\]
- `frame_rate` now returns a `Fraction`.\[5\]

**ffmpeg commands.** We did not fetch the ffmpeg documentation in this run, so the exact filter syntax is **not sourced here**. The commonly used forms below must be checked against ffmpeg's docs before the module ships:
- Sampling: `-vf fps=1/N`.
- Scene detection: `select='gt(scene,0.3)'` with `-vsync vfr` / `-fps_mode`.
- Audio extraction: `-vn -ac 1 -ar 16000`. pyannote and most ASR models expect 16 kHz mono.

**MoviePy 2.** Version 2.2.1 (21 May 2025).\[37\] Import with `from moviepy import VideoFileClip`. Use `.subclipped()` and `with_effects()`.\[34\]\[35\] The project needs Python 3.9 or later.\[37\]

**Hosted video input.**
- Gemini samples 1 FPS by default; you can set a custom frame rate; and "timestamps are added every second".\[29\]\[71\]
- The Gemini Files API stores audio at 1 Kbps, single channel.\[72\]
- Agentic video mode, in which the model loads segments on demand, exists for Gemini 3.5 Flash-Lite through 3.8 Flash.\[29\]
- No primary source in this run says Claude or OpenAI's text models take video files directly. For those, send sampled frames as images.

### 4.4 Text to speech (Priority 4)

| Model | Version (date) | Licence | Commercial? | Cloning |
|---|---|---|---|---|
| Kokoro-82M | v1.0 (27 Jan 2025) | Apache-2.0 | Yes | No (fixed voices; 54 in recent exports, secondary)\[20\]\[21\] |
| Piper (OHF-Voice/piper1-gpl) | v1.8.0 (4 Sep 2026) (secondary) | GPL-3.0; each voice licensed separately | Code: yes, with GPL obligations when distributed. Voices: check each MODEL_CARD; the project says it is intended for personal use and research (secondary).\[4\]\[18\]\[73\]\[74\] | No |
| XTTS-v2 | weights unchanged; coqui-tts fork 0.28.0, Oct 2026 (secondary)\[75\] | Code MPL-2.0; weights CPML 1.0.0\[43\]\[76\] | **No**; Coqui shut down in Jan 2024 (announced 3 Jan 2024), so no commercial licence can be bought | Yes: the coqui/XTTS-v2 model card says "Voice cloning with just a 6-second audio clip" and "Supports 17 languages" |
| MeloTTS | last commit 24 Dec 2024 (secondary) | MIT\[45\] | Yes | No |
| F5-TTS | v1 Base (12 Mar 2025); package release Jul 2026 (secondary) | Code MIT; weights **CC-BY-NC-4.0** | **No** with the official weights | Yes; at most 30 s per pass including the reference clip (secondary)\[77\]\[78\] |

Two further CPML terms matter (secondary quote of the CPML):
- Non-commercial means "you do not receive any direct or indirect payment arising from the use of the model or its output".\[2\]
- "Use of the model to train other models for commercial use is not a non-commercial purpose." Generating training data from XTTS output for a commercial model is therefore also barred.\[2\]

Latency: no primary measurements were found (section 9).

**Provider rules on cloning a real person's voice**

ElevenLabs Prohibited Use Policy (last updated 9 Oct 2026). The quote comes from a secondary verbatim copy, because the live page's collapsed text did not render. It prohibits "Cloning, synthesizing, or impersonating the voice, identity, or likeness of any living individual without their explicit and informed consent or other valid authorization, or of any deceased individual in a manner that is reasonably likely to cause harm or infringes applicable post-mortem rights". It also prohibits creating a voice "designed to be recognized as, a specific real minor."\[54\]

OpenAI:
- The Usage Policies (effective 20 Nov 2026) bar "use of someone's likeness, including their photorealistic image or voice, without their consent in ways that could confuse authenticity".\[55\]
- The custom-voices guide says: "Don't impersonate others", and "Children's voices aren't allowed".\[56\]
- A recorded consent phrase must be read verbatim by the same person whose voice is cloned. Only eligible customers can create custom voices from recordings, with at most 20 voices per organisation.\[56\]

Microsoft Azure personal voice: "you must get explicit consent from the voice talent to create each voice. You need a recorded statement from the voice talent". The en-US statement is: "I [state your first and last name] am aware that recordings of my voice will be used by [state the name of the company] to create and use a synthetic version of my voice."\[57\]

### 4.5 Real-time voice agents (Standard)

Not covered: we gathered no primary sources on Pipecat, LiveKit Agents, the OpenAI Realtime API, Silero VAD versions or latency budgets (section 9).

One partial fact: whisper.cpp ships VAD support, according to its v1.9.6 changelog.\[58\]

### 4.6 Media and privacy (Standard)

**Retention and training on uploaded media.** Not covered for any provider. This belongs with R31's text-terms findings. Re-check whether the media terms differ.

**Illinois BIPA, 740 ILCS 14/10.**
- "'Biometric identifier' means a retina or iris scan, fingerprint, voiceprint, or scan of hand or face geometry. Biometric identifiers do not include writing samples, written signatures, photographs…"\[39\]
- Biometric information is "any information, regardless of how it is captured, converted, stored, or shared, based on an individual's biometric identifier used to identify an individual."\[79\]

What this means:
- Transcribing speech is not by itself a voiceprint.
- Speaker diarization or identification that builds speaker embeddings to recognise individuals is likely covered.
- A photo is excluded, but face-recognition templates derived from photos are "scan of face geometry". Captioning a photo ("a woman at a desk") is not identification.

This reading is ours and not legal advice. Public Act 103-0769 amended 740 ILCS 14/20(b) so that an entity that "in more than one instance… obtains the same biometric identifier or biometric information from the same person using the same method of collection" has committed "a single violation", with "at most, one recovery". The Seventh Circuit (Willis v. Universal Intermodal Services, 1 Apr 2026) held that it "took effect on August 2, 2024—the same day the governor signed it into law."

**GDPR.** Article 4(14) defines biometric data as personal data from "specific technical processing relating to the physical, physiological or behavioural characteristics of a natural person, which allow or confirm the unique identification of that natural person, such as facial images or dactyloscopic data". Article 9(1) restricts processing "biometric data for the purpose of uniquely identifying a natural person". The EUR-Lex fetch failed on 30 Nov 2026, so **these quotes are unverified in this run** and must be checked against EUR-Lex. Under the GDPR, a voice or face becomes special-category data only when it is processed to identify someone uniquely.

### 4.7 Common mistakes

See section 7.

## 5. Tools

| Tool | Purpose | Current version | Released | Install or run command | Config file | Source |
|---|---|---|---|---|---|---|
| faster-whisper | Local ASR | 1.2.1 | 31 Oct 2025 | `pip install faster-whisper` | none | libraries.io/pypi/faster-whisper |
| whisper.cpp | Local ASR (C/C++) | v1.9.6 | 23 Nov 2026 | build from github.com/ggml-org/whisper.cpp | none | github.com/ggml-org/whisper.cpp |
| pyannote community-1 | Diarization | pipeline; pyannote.audio 4.0.0 | 29 Sep 2025 (secondary) | `Pipeline.from_pretrained("pyannote/speaker-diarization-community-1", token=...)` | HF token | HF model card |
| PaddleOCR | OCR / document parsing | 3.7.0 | 11 Jun 2026\[31\] | `pip install paddleocr` | YAML pipeline configs (PaddleX) | PaddleOCR README |
| Docling | Document conversion | 2.151.1 (secondary) | 19 Nov 2026\[53\] | `pip install docling` | none | docling.org (secondary) |
| MoviePy | Video editing | 2.2.1 | 21 May 2025 | `pip install moviepy==2.2.1`\[37\] | none | pypi.org/project/moviepy |
| PyAV | FFmpeg bindings | 18.1.0 (docs version) | not found | `pip install av` | none | pyav.basswood.io |
| PySceneDetect | Scene detection | 0.7 | 3 May 2026\[5\] | `pip install scenedetect` | none | GitHub discussion #549 |
| Kokoro | TTS | model v1.0 | 27 Jan 2025 | `pip install kokoro`\[20\] | none | HF model card |
| Piper | TTS | 1.8.0 (secondary) | 4 Sep 2026 | `pip install piper-tts`\[4\] | voice .onnx.json | localaimaster.com (secondary) |
| coqui-tts (XTTS host) | TTS | 0.28.0 (secondary) | Oct 2026 | `pip install coqui-tts` | none | localaimaster.com (secondary) |
| F5-TTS | TTS / cloning | v1 Base model | 12 Mar 2025 | `pip install f5-tts`\[78\] | YAML configs | github.com/swivid/f5-tts |

## 6. Changing in the next 12 months

- **26 Feb 2027:** OpenAI removes `whisper-1`, `gpt-4o-transcribe`, `gpt-4o-mini-transcribe` and `gpt-4o-transcribe-diarize`. The `/v1/audio/translations` endpoint (whisper-1 only) shuts down the same day.\[7\]\[80\] **Flag: within 12 months.**
- **15 Dec 2026:** Azure OpenAI "whisper" version 001 retires, per Microsoft Learn's model retirement schedule ("whisper | 001 | GA | 2026-12-15"). tts 001 and tts-hd 001 retire the same day. **Flag.**
- **1 Jan 2027:** Gemini introductory Flash pricing changes. This is mentioned only by a secondary source (howaiworks.ai).\[81\] Verify it.
- **Maintenance risks, with no end-of-support date published:**
  - faster-whisper: no release since Oct 2025.\[9\]
  - MoviePy: Snyk rates it "Inactive"; last release May 2025.\[38\]
  - MeloTTS: stale since Dec 2024.\[45\]
  - Piper: the Open Home Foundation is "looking for maintainers" (secondary).\[73\]
- **Open ASR Leaderboard:** it reshuffles often, with three version bumps in October and November 2026. Re-pull scores on every module update.
- **End-of-support dates:** none of these projects publishes one (rule 4). Recorded as "not published" for all.

## 7. Common mistakes, including those AI coding assistants make

1. **Writing `from moviepy.editor import VideoFileClip`.** This import fails on MoviePy 2.x. Use `from moviepy import VideoFileClip` and `.subclipped()`. Assistants still generate this: a 2025 secondary article tells readers that "using moviepy.editor is usually fine".\[34\]\[36\]
2. **Timestamping frames as `i / fps`.** This is wrong on VFR video. Use PTS (PyAV `frame.time`) or PySceneDetect ≥ 0.7.\[5\]\[32\]
3. **Assuming "open source" means commercially usable.** XTTS-v2 is CPML (non-commercial, and its outputs too).\[1\]\[42\] F5-TTS's weights are CC-BY-NC despite its MIT repository badge. Some Piper voices are restrictive, and Piper's code is now GPL-3.0.\[2\]\[4\]\[45\]\[73\]
4. **Calling a pipeline "local" when it is not.** The usual causes:
   - Defaulting to the hosted OpenAI or Google transcription paths.
   - Needing a Hugging Face token at first run to download a gated model (pyannote).
   - Calling edge-tts, which a secondary source describes as calling "a private Microsoft address".\[82\]
5. **Comparing WER across leaderboard versions or quoting LibriSpeech-era numbers.** Scores rose for every model after 2 Nov 2026.\[8\]
6. **Sending images past a model's limit or leaving OpenAI's `detail` unset.**
   - Claude silently downsizes images above 1,568 or 2,576 px.\[23\]
   - Requests with more than 20 images face a stricter size cap.\[49\]
   - OpenAI rejects images above 30,000 patches. On GPT-5.6, `auto` means no patch budget, so the cost rises sharply.\[24\]\[66\]
7. **Building on the OpenAI transcription models.** `whisper-1` and the gpt-4o transcription models are deprecated, so new code should not target them.\[7\]\[83\]
8. **Feeding stereo or 44.1 kHz audio to tools that expect 16 kHz mono.** pyannote downmixes stereo itself, but resample explicitly.\[13\]
9. **Copying PaddleOCR 2.x code.** It is "likely incompatible with PaddleOCR 3.x".\[51\]

## 8. Sources and licences

| Source | Licence | Quote? | Paraphrase? | Adapt code? | Attribution |
|---|---|---|---|---|---|
| GitHub READMEs: faster-whisper, whisper.cpp | MIT | Yes | Yes | Yes | Keep the MIT copyright notice in adapted code |
| OmniDocBench repo | Apache-2.0 | Yes | Yes | Yes | NOTICE plus a link |
| PaddleOCR docs | Apache-2.0 | Yes | Yes | Yes | NOTICE plus a link |
| MoviePy docs | MIT | Yes | Yes | Yes | Copyright notice |
| PyAV docs | BSD-3-Clause (PyAV project; docs licence not stated) | Brief | Yes | Yes, with notice | Name PyAV and keep the BSD notice |
| PySceneDetect discussion | BSD-3-Clause (project) | Brief | Yes | Yes, with notice | Link |
| pyannote model card | CC-BY-4.0 | Yes | Yes | Yes | Credit pyannote and link the licence |
| F5-TTS README | MIT (code) | Yes | Yes | Code yes; weights no | MIT notice |
| Kokoro model card | Apache-2.0 | Yes | Yes | Yes | NOTICE |
| arXiv papers (2509.14128, 2601.21957, 2603.08397) | per paper; not checked | Brief, under fair use | Yes | No code taken | Cite the paper |
| Anthropic, OpenAI and Google docs; OpenAI, ElevenLabs and Microsoft policies | Proprietary (Google dev docs are commonly CC-BY-4.0, but not verified here) | Brief only | Yes | Only short API call patterns | Name the vendor and link |
| Illinois statute (ilga.gov) | Public law | Yes | Yes | n/a | Cite the statute |
| Secondary blogs (thinkscribe.ai, localaimaster.com, cartesia.ai, promptquorum.com and others) | All rights reserved (assumed) | Brief only | Yes | No | Name and link; label "secondary" |

## 9. Not found, contested, not covered

**Not found**
- Current versions, licences, image limits and benchmark scores for Llama vision, InternVL, Gemma and SmolVLM.
- Docling's OmniDocBench score.
- Tesseract's version and accuracy.
- Word-timestamp support per engine.
- TTS latency measurements.
- Whether faster-whisper's `device="auto"` is the default.
- Whether `VideoFileClip(...).audio.write_audiofile` is unchanged in MoviePy 2.x.
- The SpeechRecognition `recognize_google` behaviour.
- Exact ffmpeg filter documentation.
- Hosted ASR languages and timestamp features.
- Gemini's maximum image size.

**Contested**
- **Gemini's default video token rate.** One Google page says "Approximately 300 tokens per second of video at default media resolution". A translated mirror of the current page, and secondary sources, say "Approximately 100 tokens per second of video at default (low) media resolution". The token guide gives "Video: 263 tokens per second".\[28\]\[29\]\[84\] Budget for about 300 tokens per second unless `media_resolution` is set to low.
- **Claude's per-image size limit above 20 images:** 2000 px (older docs) or about 3,000 px (current guidance quoted by a secondary source). The current page gives no number.\[22\]\[49\]\[63\]
- **PaddleOCR-VL-1.6's OmniDocBench v1.6 score:** 96.34 in the maintainers' README versus 96.33 in PaddlePaddle's model card.\[69\]
- **The date Coqui shut down:** some secondary sources say December 2023, but co-founder Josh Meyer announced "Coqui is shutting down. It's sad news to start the new year…" on X on 3 Jan 2024.

**Not covered (out of room)**
- Q5 in full: the Pipecat, LiveKit Agents and OpenAI Realtime versions, Silero VAD, and published latency budgets.
- Q6 retention and training terms for uploaded media per provider.
- Primary verification of the GDPR article text.

## Sources

1. [Best open-source TTS models, compared by license](https://www.cartesia.ai/learn/open-source-tts)
2. [Which Local AI Models Can You Legally Use at Work?](https://localaimaster.com/blog/llm-licences-commercial-use)
3. [F5-TTS Local Deployment: VRAM, Versions, GPU Picks](https://nexgpu.net/en/models/f5-tts/)
4. [Piper TTS Setup: Install on Windows, Linux & Raspberry Pi](https://localaimaster.com/blog/piper-tts-setup-guide)
5. [PySceneDetect v0.7 · Breakthrough/PySceneDetect · Discussion #549 · GitHub](https://github.com/Breakthrough/PySceneDetect/discussions/549)
6. [PaddleOCR-VL-1.5: Towards a Multi-Task 0.9B VLM for Robust In-the-Wild Document Parsing](https://arxiv.org/pdf/2601.21957)
7. [Deprecations](https://developers.openai.com/api/docs/deprecations?amp=)
8. [The Best Open Speech Recognition Models in 2026: ThinkScribe](https://thinkscribe.ai/en/blog/open-speech-recognition-models-2026)
9. [faster-whisper vs WhisperX vs whisper.cpp on GPUs](https://eurokommerz.at/blog/faster-whisper-whisperx-whisper-cpp-compared/)
10. [GitHub - ggml-org/whisper.cpp: Port of OpenAI's Whisper model in C/C++ · GitHub](https://github.com/ggml-org/whisper.cpp)
11. [Changelog](https://developers.openai.com/api/docs/changelog?amp=&amp=)
12. [--- tags: - pyannote - pyannote-audio - pyannote-audio-pipeline - audio](https://huggingface.co/pyannote/speaker-diarization-community-1/resolve/main/README.md?download=true)
13. [speaker-diarization-community-1 by Pyannote: Open Model](https://savrn.com/models/speaker-diarization-community-1)
14. [speaker-diarization-community-1 — pyannote Speech recognition](https://gold.safeguard.sh/models/pyannote/speaker-diarization-community-1)
15. [README.md · pyannote-community/speaker-diarization-community-1 at main](https://huggingface.co/pyannote-community/speaker-diarization-community-1/blob/main/README.md)
16. [pyannote speaker-diarization-community-1 review (2026)](https://www.reviewramble.com/models/pyannote-community-1)
17. [GitHub - SWivid/F5-TTS: Official code for "F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching" · GitHub](https://github.com/swivid/f5-tts)
18. [Piper TTS: Offline CPU Speech in 39 Languages](https://besttts.org/models/piper)
19. [Piper TTS Review: Fast Local Neural TTS](https://www.promptquorum.com/power-local-llm/piper-tts-review)
20. [README.md · hexgrad/Kokoro-82M at 4d240409f7eed58ba22a40e921be104b0ef9f958](https://huggingface.co/hexgrad/Kokoro-82M/blob/4d240409f7eed58ba22a40e921be104b0ef9f958/README.md)
21. [Kokoro 82M (speech model) (aigd.tts-kokoro) · AI Game Dev packages](https://ai-game.dev/packages/aigd.tts-kokoro)
22. [Vision - Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/vision)
23. [Claude Vision API: Image Analysis At Production Scale](https://www.developersdigest.tech/blog/claude-vision-api-production-guide)
24. [Image input token and cost calculator](https://developers.openai.com/api/docs/guides/image-cost-calculator)
25. [Images and vision](https://developers.openai.com/api/docs/guides/images-vision)
26. [Image and Vision Token Formulas: Documentation](https://tokencalculator.dev/docs/images/)
27. [Video understanding | Gemini Generate Content API (Legacy) | Google AI for Developers](https://ai.google.dev/gemini-api/docs/generate-content/video-understanding)
28. [Gemini API | Google AI for Developers](https://ai.google.dev/gemini-api/docs/interactions/video-understanding)
29. [Video understanding | Gemini API | Google AI for Developers](https://ai-google-dev.translate.goog/gemini-api/docs/video-understanding?_x_tr_sl=en&_x_tr_tl=pt&_x_tr_hl=pt&_x_tr_pto=tc)
30. [GitHub - opendatalab/OmniDocBench: \[CVPR 2025\] A Comprehensive Benchmark for Document Parsing and Evaluation · GitHub](https://github.com/opendatalab/OmniDocBench)
31. [PaddleOCR Latest Version & Release History (3.0–3.7)](https://paddleocr.dev/releases)
32. [Frames — PyAV 18.1.0 documentation](https://pyav.basswood.io/docs/stable/api/frame.html)
33. [github.com](https://github.com/PyAV-Org/PyAV/issues/32)
34. [moviepy/docs/getting\_started/updating\_to\_v2.rst at master · Zulko/moviepy · GitHub](https://github.com/Zulko/moviepy/blob/master/docs/getting_started/updating_to_v2.rst)
35. ['VideoFileClip' object has no attribute 'subclip' · Zulko/moviepy · Discussion #2333 · GitHub](https://github.com/Zulko/moviepy/discussions/2333)
36. [python - Fixing AttributeError: 'VideoFileClip' object has no attribute 'subclip' in MoviePy 2.1.2](https://iifx.dev/en/articles/456605521/fixing-attributeerror-videofileclip-object-has-no-attribute-subclip-in-moviepy-2-1-2)
37. [moviepy · PyPI](https://pypi.org/project/moviepy/2.2.1/)
38. [moviepy](https://security.snyk.io/package/pip/moviepy)
39. [(740 ILCS 14/) Biometric Information Privacy Act.](https://www.ilga.gov/Legislation/ILCS/Articles?ActID=3004&ChapterID=57&Print=True)
40. [faster-whisper 1.2.1 on PyPI - Libraries.io - security & maintenance data for open source software](https://libraries.io/pypi/faster-whisper)
41. [Updating from v1.X to v2.X — MoviePy documentation](https://zulko.github.io/moviepy/getting_started/updating_to_v2.html)
42. [Coqui TTS: XTTS v2 Voice Cloning & Setup](https://besttts.org/models/coqui-tts)
43. [Is XTTS v2 / Coqui TTS Free for Commercial Use? (2026)](https://localaimaster.com/blog/xtts-coqui-commercial-license)
44. [Best Open-Weight Text to Speech Models in 2026 Compared](https://builderai.tools/blog/open-weight-text-to-speech-models-2026)
45. [Open-Source Text-to-Speech 2026: Licences and Maintenance](https://breakwave.vercel.app/guides/open-source-text-to-speech)
46. [NLE: Non-autoregressive LLM-based ASR by Transcript Editing](https://arxiv.org/pdf/2603.08397)
47. [Canary-1B-v2 & Parakeet-TDT-0.6B-v3: Efficient and High-Performance Models for Multilingual ASR and AST](https://arxiv.org/pdf/2509.14128)
48. [Vision - Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/vision?utm_custom=tutorials)
49. [--- title: Vision](https://platform.claude.com/docs/en/build-with-claude/vision.md)
50. [PaddleOCR/README.md at main · PaddlePaddle/PaddleOCR · GitHub](https://github.com/PaddlePaddle/PaddleOCR/blob/main/README.md)
51. [--- comments: true hide: - navigation - toc --- \<div align="center"\> \<p\>](https://raw.githubusercontent.com/PaddlePaddle/PaddleOCR/main/docs/index.en.md)
52. [docling · PyPI](https://pypi.org/project/docling/2.26.0/)
53. [Docling Guide: What It Is, Install, CLI, OCR & RAG (2026)](https://docling.org/)
54. [ElevenLabs ElevenLabs Prohibited Use Policy: every version and what changed](https://ai.info/policies/elevenlabs/prohibited-use-policy)
55. [Usage policies](https://openai.com/policies/usage-policies/)
56. [Custom voices | OpenAI API](https://developers.openai.com/api/docs/guides/custom-voices)
57. Microsoft Learn
58. [Releases · ggml-org/whisper.cpp · GitHub](https://github.com/ggml-org/whisper.cpp/releases)
59. [speaker-diarization-community-1 · Model · Inferix](https://inferix.co/models/pyannote-community/speaker-diarization-community-1)
60. [Community-1 Speaker Diarization](https://www.baseten.co/library/community-1/)
61. [Image Token Calculation: OpenAI vs Claude vs Gemini](https://tokencalculator.dev/blog/image-token-calculation-openai-claude-gemini/)
62. [Vision — Claude API Docs](https://doc.jarvisuni.com/claude/api/en/build-with-claude/vision.html)
63. [Anthropic Vision API Guide](https://artificial-intelligence-wiki.com/ai-development/ai-frameworks-and-libraries/anthropic-vision-api-guide/)
64. [Claude Vision: Analyzing Images, Charts & Visual Documents](https://learn-prompting.fr/blog/claude-vision-guide)
65. [Lesson 26: Vision & Document Analysis - Mastering Claude](https://masteringclaude.com/learn/26-vision-documents.html)
66. [Vision API Cost Per Image: 2026 Pricing Compared](https://tokencost.app/blog/vision-api-cost-per-image)
67. [PaddleOCR-VL 1.6: Setup, vLLM Serving, API & Benchmarks](https://paddleocr.dev/paddleocr-vl)
68. [Docling · USASI](https://unitedstatesofamericasuperintelligence.com/open/docling/)
69. [OCR Benchmarks 2026: What Each Measures and Who Leads](https://invoicedataextraction.com/blog/ocr-benchmarks)
70. [test ffmpeg frame extraction](https://huggingface.co/spaces/andytaylor-smg/cfb40/blob/main/scripts/test_ffmpeg_frame_extraction.py)
71. [Video understanding - Google Gemini API](https://gemini-api.apidog.io/doc-965861)
72. [video-understanding.md.txt - Google AI for Developers](https://ai.google.dev/gemini-api/docs/video-understanding.md.txt)
73. [Piper TTS Alternative with Custom Voices](https://superclonica.com/en/compare/piper)
74. [Piper — voice samples, specs & how to run it — OpenSpeech](https://www.openspeech.dev/models/piper)
75. [XTTS-v2 (Coqui TTS): Local Voice Cloning in 17 Languages](https://localaimaster.com/models/coqui-tts)
76. [XTTS v2 Review: Multilingual Voice Cloning](https://www.promptquorum.com/power-local-llm/xtts-v2-review)
77. [F5-TTS: Voice Cloning Model, v1 Setup and Limits - Supavocal](https://supavocal.com/models/f5-tts)
78. [F5-TTS Setup Guide: Install, Voice Cloning, CLI & API (2026)](https://localaimaster.com/blog/f5-tts-setup-guide)
79. [Illinois Statutes Chapter 740. Civil Liabilities § 14/10](https://codes.findlaw.com/il/chapter-740-civil-liabilities/il-st-sect-740-14-10/)
80. [Create translation](https://developers.openai.com/api/reference/resources/audio/subresources/translations/methods/create/)
81. [Gemini Now Picks Which Parts of a Video to Watch](https://howaiworks.ai/blog/google-gemini-agentic-video-2026)
82. [OHF-Voice/piper1-gpl · Repo Radar](https://grasppy.com/radar/repo/OHF-Voice/piper1-gpl/)
83. [All models](https://developers.openai.com/api/docs/models/all)
84. [Understand and count tokens - Gemini API](https://aistudio.google.com/docs/tokens?generate-content=true&hl=hi)
