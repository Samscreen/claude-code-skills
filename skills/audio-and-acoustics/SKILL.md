---
name: audio-and-acoustics
description: "Sound: decibels and meters, noisy machines and neighbors, room echo, loudspeakers, microphones, digital audio, recording and mixing, live sound, podcasts, hearing. Read it before measuring, fixing, buying or recording any, and for a question on one."
license: Apache-2.0
metadata:
  reviewed: "2026-12-29"
---

# Audio and acoustics

**This page is an index. Before you answer, open the module file below that fits the request and read it** (`references/<module>.md` in this skill's folder, and each one the request spans): the module holds the facts, versions and checks an answer needs, and this page doesn't.

Sound from the source to the listener: how it's measured, how a room or a wall changes it, how it's
recorded, stored and played, and what people hear. `acoustics`, `room-acoustics`, `noise-control`,
`digital-audio`, `recording-and-mixing` and `loudspeakers-and-microphones` are at about fifth-year
level; the other three are at a working level. Ripping a CD belongs to `optical-discs`, comparing
releases and tagging them to `humanities`, and speech to text to `agent-engineering`.

## What applies to every module

These summarize the modules; they hold the cases, the facts and the reasons, so read the one that
fits before answering.

1. **Ears first.** Lower the level before a test, and send sudden hearing loss to a doctor today.
2. **Say which decibel.** A number means nothing without its reference, its weighting, its time and
   its distance.
3. **Find what limits it, then spend there.** Of two sounds, two paths or two flaws, the larger
   decides, and fixing the smaller changes almost nothing.
4. **Source, path, listener, in that order.** Quieter at the source beats a wall, and a microphone
   moved closer beats a plug-in.
5. **Stopping sound and soaking it up are different jobs.** Foam makes a room less echoey, and stops
   almost nothing passing through a wall.
6. **Match levels before comparing.** The louder one wins, whatever it is.
7. **Nothing hangs over people, burns or blocks an exit for the sake of sound.** Rigging, fire
   ratings and mains power have their own qualified people.
8. **Laws, platforms and editions change.** Give the date a limit was checked.

## What to know first

`acoustics` and `digital-audio` come before the rest, then `hearing-and-perception`. Read
`room-acoustics` and `loudspeakers-and-microphones` before `recording-and-mixing` and `live-sound`.
The math and the electronics are in `mechanical-and-electrical-engineering`: `controls-and-signals`
for spectra and filters, `differential-equations` for waves, `dynamics-and-vibration` for springs
and mounts, and `electronics` for circuits. Open the earlier one too when a request leans on it.

## Modules

Read the module that fits the request, and each one a request spans. Each holds its rules,
mistakes, audit checks, reasons, dated facts and sources.

Then search [assets/related.md](assets/related.md) for that module's line. It names what to read
first, and what's usually needed with it: open those the request needs, not all of them.

| Module | Read it for |
|---|---|
| [`acoustics`](references/acoustics.md) | Sound levels: adding, subtracting and carrying decibels over distance, A, C and Z weighting, Leq and maximums, sound power, octave bands, sound level meters, classes, calibration and phone apps, wind, humidity and barriers outdoors, and why pipes and cavities ring |
| [`digital-audio`](references/digital-audio.md) | Sound as numbers: sample rates and hidden resampling on Windows and Linux, true peaks, bit depth, dither, dBFS and dBu, equalizer filters failing at low frequency, clocks, drift, latency, how LUFS is measured, codecs, null tests |
| [`hearing-and-perception`](references/hearing-and-perception.md) | What people hear and how to prove it: loudness, masking, direction, echoes, the smallest change noticed, speech in noise, fair listening tests (ABX, MUSHRA, BS.1116), hearing aids, loops and Auracast, and ear problems that can't wait, such as sudden loss |
| [`loudspeakers-and-microphones`](references/loudspeakers-and-microphones.md) | How speakers and mics behave and connect: Thiele/Small, sealed and ported boxes, crossovers, baffle step, sensitivity, impedance, amplifier matching, bridging, 70 V lines, cables, hum and ground loops, mic data sheets and patterns, headphones, measuring a speaker in a room by gating |
| [`room-acoustics`](references/room-acoustics.md) | How a room sounds: reverberation time and when Sabine or Eyring holds, booming bass and room modes, flutter echo, absorber thickness, foam and its fire rating, bass traps, speech clarity (STI), small studios, classrooms, meeting rooms, open offices, sweep measurements, and what room correction can't fix |
| [`noise-control`](references/noise-control.md) | Making something quieter: neighbor and machine noise, walls, doors, windows and leaks, STC and Rw, bass through walls and floors, enclosures, isolators, fans, ducts and silencers, NC and RC, a noise complaint or local code, and how a worker's noise dose is counted under OSHA and NIOSH |
| [`recording-and-mixing`](references/recording-and-mixing.md) | Recording music or voice and finishing it: gain, choosing and placing mics, stereo pairs and mono, 3:1, phantom power and ribbons, compression, EQ, reverb, monitoring level, mastering for streaming, stems, session files and backups, automatic mastering and stem splitters |
| [`live-sound`](references/live-sound.md) | Sound in front of people: a meeting, service, band or outdoor event. Feedback and gain, subwoofers, delays and fills, radio microphones and what's legal in the US, in-ears, sound checks, paging, generators and weather, and hybrid meetings that echo |
| [`sound-for-video-and-podcasts`](references/sound-for-video-and-podcasts.md) | Speech to be published: recording interviews, video and podcasts, sync drift, loudness targets by platform, mono or stereo, captions, music licenses, cleaning up noise and echo, copying old tapes and records, and consent and labels for AI voices |

## When something here is wrong

If the person says advice here is wrong, out of date, failed or doesn't fit, answer their
problem first. Then say in one sentence whether the fault looks like this skill's, and why: a
fact past its check-by date, an example that fails, two rules that disagree, or a case the skill
doesn't cover. If the fault is elsewhere, such as their setup, say that instead.

When the fault is the skill's own, draft a full report they can paste as a new issue at
https://github.com/Samscreen/claude-code-skills/issues.
Give the skill and module, the plugin's version or the skill's date in its frontmatter, their
request word for word, the line of the skill that misled, what happened, what's right with its
source, and the fix you'd suggest. Leave out their private data, company detail and repository
names. File it only if they ask you to.
