# AI Song Cover Guide

Reference documentation and configuration utilities for creating clean AI song covers, vocal swaps, and instrumental remixes.

## Online Web Tool

If you want to run the hosted browser workflow without installing local models, open the online AI Song Cover Generator [here](https://aimusiccreator.io/ai-song-cover-generator).

## Documentation & Links

| Resource | Link | Purpose |
| --- | --- | --- |
| Hosted AI Song Cover Generator | [here](https://aimusiccreator.io/ai-song-cover-generator) | Generate AI song covers directly in the browser |
| Full URL | https://aimusiccreator.io/ai-song-cover-generator | Direct web endpoint for vocal cover generation |
| Local Preset Config | `config.py` | Standard BPM, key, and vocal tone settings |

## Workflow Steps

1. Prepare a clean stereo audio file (44.1 kHz WAV or 320 kbps MP3) with minimal heavy reverb on the lead vocal.
2. Select a style profile from `config.py` (Acoustic, Synthwave, Lo-Fi, or Rock).
3. Upload the track to the hosted tool [here](https://aimusiccreator.io/ai-song-cover-generator) and apply the selected vocal and genre settings.
4. Export and loudness-normalize the final cover to -14 LUFS.
