# Digital audio

Read this for sound as numbers: sample rates and hidden resampling, peaks between samples, bit depth
and dither, dBFS against dBu, equalizer filters that go wrong at low frequency, clocks and drift,
latency, loudness meters, lossy files, and null tests.

`acoustics` holds decibels, weighting and sound level meters, `hearing-and-perception` what a
listener can tell apart, `sound-for-video-and-podcasts` each platform's loudness target,
`music-and-recordings` hi-res claims, and `audio-cd-ripping` proving a CD copy. It builds on
`acoustics`, `controls-and-signals` (aliasing, windows, tone against density scaling),
`applied-mathematics` (logarithms, Fourier, cancellation), `numerical-methods` (float precision),
`digital-and-embedded-systems` (fixed point, buffers) and `operating-systems` (scheduling).

## Rules

### Levels and bits

1. **Say which dBFS.** A full-scale sine reads 0 dBFS on a peak meter and on an RMS meter that takes
   the sine as its reference. Plain RMS math reads it as −3.01. Write the convention beside every
   "−20 dBFS RMS", or a calibration is 3 dB out.
2. **dBFS becomes volts only through a converter's data sheet.** dBu is re 0.775 V and dBV re 1 V,
   so dBV = dBu − 2.22. If 0 dBFS leaves as +18 dBu, a −20 dBFS sine is −2 dBu, 0.615 V, −4.2 dBV.
3. **Dither whenever bits are dropped, once, last.** Triangular dither, two steps wide, turns
   distortion into steady hiss: 93.3 dB below a full-scale sine at 16 bits. FFmpeg's resampler
   doesn't by default (fact `dig-dither`). Measured here with FFmpeg 6.1.1, a 1 kHz tone at −90 dBFS
   went from 24 to 16 bits with a third harmonic only 17 dB below it. With
   `dither_method=triangular`, no harmonic showed above the noise, below −137 per bin. Noise shaping
   moves the hiss to where ears are weak. Process nothing after it.
4. **Record at 24 bits and stop there.** Microphones are noisier than that. 32-bit float is for
   processing: values above 0 dBFS survive until something makes them integers.

### Peaks

5. **Sample peak isn't the peak.** The wave goes higher between samples: up to 3.01 dB for a tone at
   a quarter of the sample rate. Four-times oversampling still under-reads by up to 0.17 dB there
   and 0.69 at half the rate.
6. **Lossy coding moves peaks up.** Measured here on a dense synthetic mix at −8 LUFS, limited to −1
   dBTP (true peak): 128 kbit/s copies decoded to +0.7 dBTP in FFmpeg's AAC and +1.0 in Vorbis, and
   256 kbit/s AAC to +0.75. Measure your own, decoded. For loud masters at low rates, start at −2.

### Rate and clock

7. **Find every resampler in the path.** A good one is inaudible, but it spoils a measurement or a
   bit-exact claim.
   - **Linux, PipeWire:** the stock graph runs at 48 kHz. Other rates need `allowed-rates`, which is
     off by default (fact `dig-pwrates`), and it changes only while devices are idle. Set
     `default.clock.allowed-rates = [ 44100 48000 96000 ]` under `context.properties` in a file
     ending `.conf` in `~/.config/pipewire/pipewire.conf.d/`, restart PipeWire, and read the live
     rate with `pw-top`.
   - **Windows:** shared mode runs at the format set for the device (fact `dig-shared`), and
     everything else is resampled into it. Exclusive mode goes to the device untouched (fact
     `dig-exclusive`).
   - Any volume setting but 100% ends it on either.
8. **Choose the driver by the job.** ASIO on Windows and JACK on Linux, alone or through PipeWire,
   give small fixed buffers. Windows' own ASIO driver wasn't released when read on 2026-12-29 (fact
   `dig-asio`): use the interface maker's.
9. **One clock.** Two devices both "at 48 kHz" differ by tens of parts per million. Word clock,
   ADAT, S/PDIF, Dante and USB each need one leader and everything else following. A Dante device
   taking outside word clock while another leads loses sync and is muted (fact `dig-dante`): make
   that device the leader, or take its outside clock away.
10. **Two USB interfaces joined in software drift** unless one is resampled to follow the other. 30
    parts per million is 108 ms an hour.
11. **Count jitter, don't fear it.** Random clock jitter limits signal to noise to −20 log(2πf·t): 1
    ns gives 78 dB at 20 kHz and 104 dB at 1 kHz. Clicks and dropouts are lost sync, not jitter.
12. **Latency is more than the buffer.** 128 samples at 48 kHz is 2.7 ms, once in and once out, plus
    converters, USB and plug-ins. Play a click out and record it back for the true figure.

### Filters

13. **Build low filters in 64-bit float, or in another structure.** At 192 kHz, a biquad (two poles,
    two zeros) at 20 Hz has 1 + a1 + a2 near 4 × 10⁻⁷, a difference between numbers near 2. In
    32-bit, rounding is a large part of it: near 20 Hz the gain came out more than 2 dB wrong, and
    nothing reports it. At 48 kHz the same error stays under 0.2 dB. A state-variable filter, or a
    lower rate, also cures it.
14. **Never run a high-order filter as one long polynomial.** SciPy warns of it (fact `dig-tf`) but
    still returns that form by default. Measured here with SciPy: a Butterworth band-pass, 20 to 40
    Hz at 48 kHz, `butter(4, …)`, had poles at 1.017 and blew up. Ask for `sos`.
15. **Expect cramping near the top.** Cookbook equalizers use the bilinear transform (fact
    `dig-blt`), which squeezes the response toward half the sample rate. A 10 kHz second-order
    low-pass is −27.5 dB at 20 kHz when run at 48 kHz, and −12.3 in the analog original. Run it at
    twice the rate if that matters.
16. **Pick phase for the job.** Minimum phase rings only after a hit and adds almost no delay.
    Linear phase keeps the waveform's shape but rings before it, and delays by half its length.
    Never blend it with an undelayed path.

### Spectra and loudness

17. **State the transform's size with any noise floor.** For a Hann window, floor per bin = noise
    level − 10 log(N/2) + 1.76 dB. Dithered 16-bit noise at −93.3 dB shows as −136.7 with 65,536
    points, with no resolution gained.
18. **LUFS is gated.** Weight each channel, take 400 ms blocks every 100 ms, sum the channels'
    power, drop blocks under −70 LUFS, average, then drop those over 10 below that average (fact
    `dig-gate`). So quiet passages may count for nothing.
19. **Mono played from two speakers is 3 dB louder than one channel measures.** FFmpeg's `loudnorm`
    treats a mono file as one channel unless told `dual_mono=true` (fact `dig-dualmono`).
20. **Check what `loudnorm` wrote.** In dynamic mode it works at 192 kHz (fact `dig-lnrate`). A
    24-bit 48 kHz WAV given one pass with no output options came out at 192 kHz, 16-bit, undithered
    (measured here, 6.1.1). Measure first, pass the results in with `linear=true`, and set rate and
    format. It still returns to dynamic if a condition fails (fact `dig-dynamic`), so read
    "Normalization Type".

### Which method, and where it stops

| Question | Method | Stops working when |
|---|---|---|
| Are two files the same? | Compare decoded samples, or invert one and sum | Anything between them is lossy |
| What did a process change? | Null after aligning and matching gain | The process moves timing |
| Does the change matter? | Listening test, `hearing-and-perception` | You use null depth instead |
| Is it clipped? | Oversampled peak, plus runs of equal samples | It was clipped, then turned down or coded |

### Worked examples

- **Gated loudness.** Half a program is at −20 LUFS and half at −28. The mean power is −22.4, the
  gate sits at −32.4, and both halves count: **−22.4**. Make the quiet half −35: the first average
  is −22.9, the gate −32.9, and it drops out: **−20.0**. The code agrees.
- **A null that looks bad.** A gain error of 0.1 dB leaves 20 log(1 − 10^(−0.1/20)) = **−38.8 dB**.
  A 0.1-sample delay at 10 kHz and 48 kHz leaves 2 sin(πft) = **−17.7 dB**. Subtracting real sines
  agrees.
- **A 20 Hz low-pass at 192 kHz, Q 0.7071, 32-bit coefficients.** 1 + a1 + a2 should be 4.28 × 10⁻⁷
  and becomes 4.77 × 10⁻⁷, 11% high. Gain at DC falls by **0.94 dB**. The corner goes as the root,
  to **21.1 Hz**, and solving for the poles gives 21.1. From 16 to 24 Hz the error ran from −2.3 to
  +2.7 dB.

```python
import numpy as np
from scipy.signal import lfilter

def lufs(x, fs=48_000):  # rows are samples, columns left and right; 48 kHz only
    x = lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285],
                [1, -1.69065929318241, 0.73248077421585], x, axis=0)
    x = lfilter([1, -2, 1], [1, -1.99004745483398, 0.99007225036621], x, axis=0)
    size, hop = fs * 2 // 5, fs // 10
    z = np.array([(x[i:i + size] ** 2).mean(axis=0).sum()
                  for i in range(0, len(x) - size + 1, hop)])
    level = lambda power: -0.691 + 10 * np.log10(power + 1e-30)
    z = z[level(z) > -70]
    return level(z[level(z) > level(z.mean()) - 10].mean())

def tone(*parts):  # (seconds, peak dBFS), 1 kHz
    return np.concatenate([10 ** (db / 20) * np.sin(2 * np.pi * np.arange(int(48_000 * s)) / 48)
                           for s, db in parts])[:, None]

assert abs(lufs(np.repeat(tone((20, -18)), 2, axis=1)) + 18.0) < 0.1
assert abs(lufs(tone((20, -18))) + 21.0) < 0.1                         # one channel
five = tone((20, -26), (20.1, -20), (20, -26))                         # EBU test signal 5
assert abs(lufs(np.repeat(five, 2, axis=1)) + 23.0) < 0.1
assert abs(lufs(np.repeat(tone((60, -20), (60, -35)), 2, axis=1)) + 20.0) < 0.1
```

### Second checks

- A 1 kHz stereo sine peaking at −18 dBFS must read −18.0 LUFS (fact `dig-tone`).
- A file nulled against itself must give digital silence.

## Mistakes

- **"The null is only 3 dB down, so the codec is terrible."** It's misaligned. Raw AAC decoded 1,024
  samples late here. The same audio in an MP4 file lined up, and nulled at −23 dB.
- **Judging a codec by null depth.** It hides error under louder sound on purpose.
- **Re-encoding lossy to lossy.** Ten passes of 128 kbit/s MP3 took the error here from 17 dB below
  the music to 7. Make each from a lossless master.
- **"Phase" for polarity.** Polarity flips every frequency's sign. Delay turns each by a different
  angle, so a flip can't undo it.
- **"Higher sample rates draw a smoother wave."** The output is already the one smooth wave through
  the samples.
- **Upsampling, or padding 16 bits to 24,** and calling it a better master.

## Audit

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Archive | The only master is lossy | `BLOCKER` | Find or remake a lossless one |
| Clocks | Two leaders, or a device on its own clock | `BLOCKER` | Rule 9 |
| Loudness tool | Output rate, bits and mode unread | `GAP` | Rule 20 |
| Bit-exact claim | No live rate or null shown | `GAP` | Rule 7 |
| Low filters | 32-bit coefficients, or long polynomials | `GAP` | Rules 13, 14 |
| Peaks | Sample peak on a file bound for a codec | `GAP` | Rules 5, 6 |
| Bit reduction | No dither stated | `DRIFT` | Rule 3 |
| Level figures | dBFS RMS with no convention | `DRIFT` | Rule 1 |

## Why

**Look for hidden resampling before arguing about formats.** A desktop's defaults decide what
reaches the converter, and no message appears. Others install a "bit-perfect" player and trust it.
Checking costs a minute. For everyday listening, skip it.

**Measure the decoded file, not the master.** The listener hears the decoder's output. Many limit to
−0.3 dBFS because CD never coded anything. Leaving 1 or 2 dB costs level only where nothing
normalizes. A lossless-only release can sit closer to 0.

## Facts

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `dig-gate` | The second gate | [EBU Tech 3341, 2023](https://tech.ebu.ch/docs/tech/tech3341.pdf) | "using a relative gating threshold, 10 LU below the absolute-gated loudness level" | 2026-12-29 | 2028-12-29 |
| `dig-tone` | A meter's tone test | [EBU Tech 3341, 2023](https://tech.ebu.ch/docs/tech/tech3341.pdf) | "The meter should read −18.0 LUFS" | 2026-12-29 | 2028-12-29 |
| `dig-lnrate` | `loudnorm` upsamples | [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html) | "In dynamic mode, to accurately detect true peaks, the audio stream will be upsampled to 192 kHz." | 2026-12-29 | 2027-12-29 |
| `dig-dynamic` | It can leave linear mode | [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html) | "If any of these conditions aren’t met, normalization mode will revert to dynamic" | 2026-12-29 | 2027-12-29 |
| `dig-dualmono` | Mono files | [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html) | "its EBU R128 measurement will be perceptually incorrect" | 2026-12-29 | 2027-12-29 |
| `dig-dither` | No dither by default | [FFmpeg resampler](https://ffmpeg.org/ffmpeg-resampler.html) | "Set dither method. Default value is 0." | 2026-12-29 | 2027-12-29 |
| `dig-pwrates` | Other rates are off | [PipeWire configuration](https://docs.pipewire.org/page_man_pipewire_conf_5.html) | "Note that this is not enabled by default for now because of various kernel and Bluetooth issues." | 2026-12-29 | 2027-12-29 |
| `dig-shared` | Windows shared mode | [Microsoft, user-mode audio](https://learn.microsoft.com/en-us/windows/win32/coreaudio/user-mode-audio-components) | "In shared mode, the client must open the stream in the mix format that is currently in use by the audio engine" | 2026-12-29 | 2027-12-29 |
| `dig-exclusive` | Windows exclusive mode | [Microsoft, device formats](https://learn.microsoft.com/en-us/windows/win32/coreaudio/device-formats) | "In exclusive mode, the application and device exchange audio data directly, without intervention by the audio engine." | 2026-12-29 | 2027-12-29 |
| `dig-asio` | Windows' own ASIO driver | [Microsoft, Low-Latency-Audio](https://raw.githubusercontent.com/microsoft/Low-Latency-Audio/main/README.md) | "There is no public release of the driver, yet." | 2026-12-29 | 2027-03-29 |
| `dig-dante` | Two Dante leaders | [Audinate, clock synchronization](https://dev.audinate.com/GA/dante-controller/userguide/webhelp/content/clock_synchronization.htm) | "will lose sync with the Dante network and will eventually be muted" | 2026-12-29 | 2027-12-29 |
| `dig-tf` | Long polynomials fail | [SciPy 1.18, butter](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.butter.html) | "can result in unstable or incorrect filtering due to floating point numerical precision issues" | 2026-12-29 | 2027-12-29 |
| `dig-blt` | Cookbook filters | [Audio EQ Cookbook](https://webaudio.github.io/Audio-EQ-Cookbook/audio-eq-cookbook.html) | "using the Bilinear Transform (BLT)" | 2026-12-29 | 2028-12-29 |

## Sources

| Source | Used for | License |
|---|---|---|
| EBU, FFmpeg, PipeWire, Microsoft, Audinate, SciPy, W3C | The facts above | Their own terms, short quotes |

ITU-R BS.1770-5 couldn't be opened: the coefficients above are the commonly published ones, checked
against EBU test signals and FFmpeg's meter. Codec figures: one synthetic mix, FFmpeg 6.1.1. No
interface was measured. No licensed or academic expert in audio has reviewed this.
