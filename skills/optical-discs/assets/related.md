# What goes with each module

Written by `skillcheck --links` from the list in the source repository,
`docs/module-links.jsonl`. Change it there.

- **First:** the module builds on it. Open it unless the request doesn't touch it.
- **With:** usually needed together. Open it if the request spans both.
- **See:** only if the request reaches that far.
- **Leads to:** modules that build on this one.

The skill that holds a module is in brackets after it, or before a list of them. If you don't have
that skill, say so and go on.

- `optical-drives` **See:** testing: `acceptance-runs`; operations: `linux`. **Leads to:** `audio-cd-ripping`, `drive-firmware`, `drive-profiles`, `drive-study`, `video-and-data-discs`.
- `audio-cd-ripping` **First:** `optical-drives`: the drive's features, read offset and C2 support. **See:** `drive-profiles`, `drive-study`, `video-and-data-discs`; audio-and-acoustics: `digital-audio`, `sound-for-video-and-podcasts`.
- `video-and-data-discs` **First:** `optical-drives`: identifying the drive and Linux permissions. **See:** `audio-cd-ripping`, `drive-firmware`.
- `drive-firmware` **First:** `optical-drives`: identifying a drive, permissions and commands that ruin it. **With:** `drive-profiles`: telling a drive's real maker from its label. **See:** `drive-study`, `video-and-data-discs`.
- `drive-profiles` **First:** `optical-drives`: drive commands, permissions and which are dangerous. **With:** `drive-firmware`: telling a drive's real maker from its label; `drive-study`: finding out what a drive's settings really do. **See:** `audio-cd-ripping`.
- `drive-study` **First:** `optical-drives`: the basic commands, permissions and ones never to send. **With:** `drive-profiles`: finding out what a drive's settings really do. **See:** `audio-cd-ripping`, `drive-firmware`.
