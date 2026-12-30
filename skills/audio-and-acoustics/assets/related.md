# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

A name in brackets is the skill that holds it. If you don't have that skill, say so and go on.

- `acoustics` **See:** `applied-mathematics` (mechanical-and-electrical-engineering),
  `controls-and-signals` (mechanical-and-electrical-engineering), `differential-equations`
  (mechanical-and-electrical-engineering), `digital-audio`, `engineering-calculations`
  (mechanical-and-electrical-engineering), `physics-motion-and-energy` (math-and-science-basics),
  `recording-and-mixing`, `sound-for-video-and-podcasts`. **Leads to:** `hearing-and-perception`,
  `live-sound`, `loudspeakers-and-microphones`, `noise-control`, `room-acoustics`.
- `digital-audio` **With:** `controls-and-signals` (mechanical-and-electrical-engineering):
  sampling, aliasing and reading a spectrum; `music-and-recordings` (humanities): hi-res, loudness
  and comparing masters fairly. **See:** `acoustics`, `applied-mathematics`
  (mechanical-and-electrical-engineering), `audio-cd-ripping` (optical-discs),
  `digital-and-embedded-systems` (computer-science), `hearing-and-perception`,
  `loudspeakers-and-microphones`, `numerical-methods` (mechanical-and-electrical-engineering),
  `operating-systems` (computer-science). **Leads to:** `recording-and-mixing`,
  `sound-for-video-and-podcasts`.
- `hearing-and-perception` **First:** `acoustics`: decibels, weighting and how loudness changes with
  level. **With:** `music-and-recordings` (humanities): blind listening tests with levels matched.
  **See:** `designing-experiments` (research-and-decisions), `digital-audio`, `live-sound`,
  `loudspeakers-and-microphones`, `machine-safety` (manufacturing), `noise-control`,
  `probability-and-statistics` (data), `recording-and-mixing`, `room-acoustics`,
  `sound-for-video-and-podcasts`.
- `loudspeakers-and-microphones` **First:** `acoustics`: decibels, distance and wavelength behind a
  data sheet. **With:** `live-sound`: loudspeaker coverage, mic patterns and balanced lines;
  `recording-and-mixing`: mic types, phantom power, hum and monitor speakers; `room-acoustics`:
  telling the speaker's bass from the room's. **See:** `circuits-and-motors`
  (mechanical-and-electrical-engineering), `controls-and-signals`
  (mechanical-and-electrical-engineering), `differential-equations`
  (mechanical-and-electrical-engineering), `digital-audio`, `electronics`
  (mechanical-and-electrical-engineering), `hearing-and-perception`, `sound-for-video-and-podcasts`.
- `room-acoustics` **First:** `acoustics`: decibels, octave bands and resonance before treating a
  room. **With:** `live-sound`: echo and speech clarity in a hall; `loudspeakers-and-microphones`:
  telling the speaker's bass from the room's; `noise-control`: absorbing sound in a room against
  blocking it. **See:** `applied-mathematics` (mechanical-and-electrical-engineering),
  `controls-and-signals` (mechanical-and-electrical-engineering), `differential-equations`
  (mechanical-and-electrical-engineering), `hearing-and-perception`, `recording-and-mixing`,
  `sound-for-video-and-podcasts`.
- `noise-control` **First:** `acoustics`: measuring levels, background noise and octave bands.
  **With:** `dynamics-and-vibration` (mechanical-and-electrical-engineering): choosing mounts that
  keep a machine from shaking the floor; `machine-safety` (manufacturing): exposure limits and the
  hearing program for loud machines; `room-acoustics`: absorbing sound in a room against blocking
  it. **See:** `engineering-materials` (mechanical-and-electrical-engineering),
  `hearing-and-perception`, `live-sound`, `recording-and-mixing`.
- `recording-and-mixing` **First:** `digital-audio`: headroom, true peak, bit depth and loudness
  meters. **With:** `loudspeakers-and-microphones`: mic types, phantom power, hum and monitor
  speakers; `sound-for-video-and-podcasts`: mic distance, gain and cleaning up a voice. **See:**
  `acoustics`, `circuits-and-motors` (mechanical-and-electrical-engineering),
  `hearing-and-perception`, `live-sound`, `music-and-recordings` (humanities), `noise-control`,
  `room-acoustics`.
- `live-sound` **First:** `acoustics`: decibels, distance and adding loudspeaker levels. **With:**
  `loudspeakers-and-microphones`: loudspeaker coverage, mic patterns and balanced lines;
  `room-acoustics`: echo and speech clarity in a hall. **See:** `circuits-and-motors`
  (mechanical-and-electrical-engineering), `hearing-and-perception`, `machine-safety`
  (manufacturing), `noise-control`, `recording-and-mixing`, `sound-for-video-and-podcasts`.
- `sound-for-video-and-podcasts` **First:** `digital-audio`: sample rates, true peak and how
  loudness is computed. **With:** `recording-and-mixing`: mic distance, gain and cleaning up a
  voice. **See:** `acoustics`, `audio-cd-ripping` (optical-discs), `hearing-and-perception`,
  `live-sound`, `loudspeakers-and-microphones`, `multimodal-pipelines` (agent-engineering),
  `music-and-recordings` (humanities), `room-acoustics`.
