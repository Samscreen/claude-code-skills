# Multimodal pipelines

Read this for turning speech, images, documents or video into input a model can use, or speaking
its reply: transcription, vision models and OCR, frames and audio from video, text to speech, and
the licenses and privacy rules that come with each.

Choosing a local or hosted model, and what a provider keeps of text, is `model-choice`; the agent
loop around a pipeline is `agent-harness`. Personal data in general is the security skill's
`privacy-and-compliance`. Recording clear speech in the first place, and why cleaning it up can make
a transcript worse, is `sound-for-video-and-podcasts` in `audio-and-acoustics`.

## Rules

1. **Check the license of every model and voice before it ships,** weights as well as code: some
   forbid commercial use.
2. **Know what each step sends where.** A "local" pipeline that calls a cloud service isn't
   local.
3. **Timestamp video frames by their presentation time,** never frame number divided by frame
   rate.
4. **Resize images to the model's limit yourself,** and count their tokens before sending.
5. **Treat a voice or a face as personal data,** and as biometric data once you identify who it
   is.

### Speech to text

| Choice | License | Runs offline | Note |
|---|---|---|---|
| whisper.cpp | MIT | Yes | Active: v1.9.6 (fact `whispercpp-tag`) |
| faster-whisper | MIT | Yes | No release since 1.2.1 of 2025-10-31 (fact `faster-whisper`) |
| NVIDIA Parakeet TDT 0.6B v3 | CC-BY-4.0, attribution required (fact `parakeet-license`) | Yes | 25 European languages |
| OpenAI `whisper-1` and the `gpt-4o` transcription models | Hosted | No | Removed on 2027-02-26, for `gpt-transcribe` or `gpt-live-transcribe` (fact `openai-stt-removal`) |
| SpeechRecognition's `recognize_google` | Hosted | No | Sends audio to Google, on a shared key that "may be revoked" (fact `sr-google`) |

- **Diarization (who spoke when):** pyannote's `speaker-diarization-community-1` is CC-BY-4.0
  (fact `pyannote-license`), and downloading it means accepting its terms on Hugging Face.
- **Compare word error rates from one benchmark run.** Leaderboards change their test sets, so
  a model card's figure and today's leaderboard aren't comparable.

### Images and documents

| Model | Image limit | How images count |
|---|---|---|
| Claude | 8000×8000 px, stricter above 20 images in a request (fact `claude-image-limit`) | ⌈width / 28⌉ × ⌈height / 28⌉ tokens, up to each model's cap (fact `claude-image-tokens`) |
| OpenAI | Rejected above 30,000 patches after resizing (fact `openai-image-limit`) | 32×32 px patches |
| Gemini | Per request and file limits on its page | 258 tokens per image or frame, 66 at low resolution (fact `gemini-frame-tokens`) |

- **For tables and layout, use a document model or parser,** not a general vision model.
  PaddleOCR 3.x isn't compatible with code for 2.x (fact `paddleocr-3`); Docling is MIT.
- **Downscale before sending:** an image past the limit is resized by the provider anyway, and
  the tokens you pay for depend on the size that arrives.

### Video

Sample frames with ffmpeg, whose `fps` filter drops or duplicates frames to a constant rate
(fact `ffmpeg-fps`), and take the audio as 16 kHz mono for speech models:

```sh
video="input.mp4"
mkdir -p frames
ffmpeg -i "$video" -vf fps=1 -frame_pts 1 frames/frame_%06d.jpg
ffmpeg -i "$video" -vn -ac 1 -ar 16000 audio.wav
```

- **Frame timestamps come from each frame's presentation time:** `frame.time` in PyAV (fact
  `pyav-time`). Frame number divided by the reported rate drifts on variable-frame-rate video,
  which phones and screen recordings produce.
- **MoviePy 2 removed `moviepy.editor`** (fact `moviepy-editor`), so code written for 1.x fails
  to import.
- **Gemini takes video directly,** sampling one frame a second, with 32 tokens a second of audio
  (fact `gemini-frame-tokens`). Long video at full rate costs accordingly.

### Text to speech

| Voice | License | Commercial use |
|---|---|---|
| Kokoro-82M | Apache 2.0 (fact `kokoro-license`) | Yes; no voice cloning |
| Piper | GPL-3.0 (fact `piper-license`); each voice has its own license | Yes, under the GPL's terms |
| XTTS-v2 | Coqui Public Model License (fact `xtts-license`) | **No:** non-commercial use only, and Coqui has closed, so there's no one to buy a license from |
| F5-TTS | Code MIT; pretrained weights CC-BY-NC (fact `f5-license`) | **No,** with the published weights |

**Cloning a real person's voice needs their consent.** OpenAI's usage policies forbid using
someone's likeness or voice without consent in ways that could confuse authenticity (fact
`openai-voice-policy`).

### Privacy

- **A recording or photo of a person is personal data.** Under the GDPR, biometric data includes
  facial images processed to identify someone (fact `gdpr-biometric`). Transcribing speech
  isn't identification; recognizing a speaker or a face is.
- **Hosted APIs keep uploads under their own terms,** which may differ from text; read them for
  audio, images and video (`model-choice`).

## Mistakes

- **`import moviepy.editor`,** which MoviePy 2 removed.
- **`recognize_google` in a pipeline called local or private.**
- **Timestamps from frame number ÷ frame rate** on a phone or screen recording.
- **XTTS-v2 or F5-TTS's weights in a product.** Both forbid commercial use.
- **Sending full-resolution images,** paying for tokens the provider downscales away.
- **A model card's word error rate compared with a current leaderboard's.**
- **Speaker or face recognition without a lawful basis or consent.**

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| A model or voice forbids commercial use | Each model's and voice's license, weights included | `BLOCKER` in a product | A permissive model (rule 1) |
| A "local" step calls a service | Imports and endpoints: `recognize_google`, hosted APIs | `GAP`; `BLOCKER` where data may not leave | A local model (rule 2) |
| Frame times from frame numbers | Timestamp code | `GAP` | Presentation time (rule 3) |
| Images sent unresized | The upload path | `DRIFT` | Resize to the limit (rule 4) |
| People identified without a basis | Speaker or face recognition | `BLOCKER` | Consent or a lawful basis (rule 5) |

## Why

### Licenses, weights included

- **The reason:** the code's license often differs from the weights', and two popular voices'
  weights forbid commercial use. **Cost:** a license check per model, and sometimes a
  weaker one.

### Presentation time

- **The reason:** variable-frame-rate video is common, and frame-count arithmetic puts a frame at
  the wrong second, so its caption or transcript lines up wrong. **Cost:** reading the stream's
  timestamps instead of counting.

### Resizing and counting

- **The reason:** each provider counts image tokens its own way, and oversize images cost tokens
  for detail that's thrown away. **Cost:** a resize step.

### Biometric data

- **The reason:** identifying a person from a voice or face is special-category data under the
  GDPR, and some US states regulate voiceprints too. **Cost:** a lawful basis or consent, and
  sometimes not identifying people at all.

## Facts

Versions, dates and defaults, each named elsewhere in this module by its ID. Checked 2026-12-01.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `whispercpp-tag` | whisper.cpp's newest tag is v1.9.6 | `git ls-remote --tags https://github.com/ggml-org/whisper.cpp` | `refs/tags/v1.9.6` | 2026-12-01 | 2027-03-01 |
| `faster-whisper` | faster-whisper's newest release is 1.2.1, of 2025-10-31 | [PyPI](https://pypi.org/pypi/faster-whisper/json) | `"version":"1.2.1"` | 2026-12-28 | 2027-03-01 |
| `parakeet-license` | Parakeet TDT 0.6B v3 is CC-BY-4.0 | [Model card](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3/raw/main/README.md) | "license: cc-by-4.0" | 2026-12-01 | 2027-06-01 |
| `openai-stt-removal` | OpenAI's transcription models go on 2027-02-26 | [Deprecations](https://developers.openai.com/api/docs/deprecations) | "gpt-live-transcribe or gpt-transcribe" | 2026-12-01 | 2027-02-26 |
| `sr-google` | `recognize_google` sends audio to Google on a shared key | [Source](https://raw.githubusercontent.com/Uberi/speech_recognition/master/speech_recognition/recognizers/google.py) | "may be revoked by Google at any time" | 2026-12-01 | 2027-06-01 |
| `pyannote-license` | pyannote's community diarization model is CC-BY-4.0 | [Model card](https://huggingface.co/pyannote-community/speaker-diarization-community-1/raw/main/README.md) | "released under the CC-BY-4.0 license" | 2026-12-01 | 2027-06-01 |
| `claude-image-limit` | Claude takes images up to 8000×8000 px | [Vision](https://platform.claude.com/docs/en/build-with-claude/vision) | "The maximum dimensions for each image are 8000x8000 px." | 2026-12-01 | 2027-03-01 |
| `claude-image-tokens` | An image costs ⌈w/28⌉ × ⌈h/28⌉ tokens | [Vision](https://platform.claude.com/docs/en/build-with-claude/vision) | "⌈width / 28⌉ × ⌈height / 28⌉ visual tokens" | 2026-12-26 | 2027-03-26 |
| `openai-image-limit` | OpenAI rejects images above 30,000 patches | [Image costs](https://developers.openai.com/api/docs/guides/image-cost-calculator) | "The API rejects images above 30,000 patches after resizing." | 2026-12-01 | 2027-03-01 |
| `gemini-frame-tokens` | Gemini: 258 tokens a frame, 32 a second of audio | [Video understanding](https://ai.google.dev/gemini-api/docs/generate-content/video-understanding) | "frames are tokenized at 258 tokens per frame" | 2026-12-01 | 2027-03-01 |
| `paddleocr-3` | PaddleOCR 2.x code is likely incompatible with 3.x | [Docs](https://raw.githubusercontent.com/PaddlePaddle/PaddleOCR/main/docs/index.en.md) | "is likely incompatible with PaddleOCR 3.x" | 2026-12-01 | 2027-06-01 |
| `ffmpeg-fps` | ffmpeg's `fps` filter makes a constant rate | [Filters](https://ffmpeg.org/ffmpeg-filters.html) | "Convert the video to specified constant frame rate by duplicating or dropping frames as necessary." | 2026-12-01 | 2027-12-01 |
| `pyav-time` | PyAV's `frame.time` is the presentation time | [Frame](https://pyav.basswood.io/docs/stable/api/frame.html) | "The presentation time in seconds for this frame." | 2026-12-01 | 2027-06-01 |
| `moviepy-editor` | MoviePy 2 removed `moviepy.editor` | [Updating to v2](https://raw.githubusercontent.com/Zulko/moviepy/master/docs/getting_started/updating_to_v2.rst) | "the moviepy.editor namespace no longer exists" | 2026-12-01 | 2027-12-01 |
| `kokoro-license` | Kokoro-82M is Apache 2.0 | [Model card](https://huggingface.co/hexgrad/Kokoro-82M/raw/main/README.md) | "license: apache-2.0" | 2026-12-01 | 2027-06-01 |
| `piper-license` | Piper is GPL-3.0 | [COPYING](https://raw.githubusercontent.com/OHF-Voice/piper1-gpl/main/COPYING) | "GNU GENERAL PUBLIC LICENSE" | 2026-12-01 | 2027-06-01 |
| `xtts-license` | XTTS-v2 allows non-commercial use only | [LICENSE](https://huggingface.co/coqui/XTTS-v2/raw/main/LICENSE.txt) | "allows only non-commercial use of a machine learning model and its outputs" | 2026-12-01 | 2027-06-01 |
| `f5-license` | F5-TTS's pretrained weights are CC-BY-NC | [README](https://raw.githubusercontent.com/SWivid/F5-TTS/main/README.md) | "The pre-trained models are licensed under the CC-BY-NC license" | 2026-12-01 | 2027-06-01 |
| `openai-voice-policy` | OpenAI forbids using a voice without consent | [Usage policies](https://openai.com/policies/usage-policies/) | "use of someone's likeness, including their photorealistic image or voice, without their consent" | 2026-12-01 | 2027-06-01 |
| `gdpr-biometric` | GDPR biometric data includes facial images | [Article 4, UK GDPR](https://www.legislation.gov.uk/eur/2016/679/article/4) | "such as facial images or dactyloscopic data" | 2026-12-01 | 2027-12-01 |

## Sources

Every source, with its license and how this module uses it: quoted, adapted with a notice, or
stated in our own words with a link.

| Source | Used for | License |
|---|---|---|
| Model cards and license files on Hugging Face and GitHub | Licenses | Short quotes |
| Anthropic, OpenAI and Google documentation | Limits, tokens, deprecations, policy | Short quotes |
| ffmpeg, PyAV, MoviePy, PaddleOCR and SpeechRecognition documentation | Video, documents, speech | Short quotes; the commands are ours |
| [legislation.gov.uk](https://www.legislation.gov.uk/eur/2016/679/article/4) | The GDPR's definition, as retained in UK law with the same wording | Open Government Licence |
| Research R32, and the compendium intake | Leads, each checked again | Our own |
