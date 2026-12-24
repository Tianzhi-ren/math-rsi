# Homepage evolution replay · v8.1

[Visual tour](../../../docs/HOMEPAGE.md) · [Figure gallery](../README.md) · [Seven results and scope](../../../case-studies/README.md)

[![Actual MathRSI homepage replay from v0 through v8.1 Current](evolution.gif?v=8.1-dec20)](evolution.mp4?v=8.1-dec20)

- GIF: 1800 × 624, 17.24 seconds, 25 fps, 1,642,082 bytes.
- MP4: 2740 × 950, 17.24 seconds, 25 fps, H.264/yuv420p, 688,036 bytes.
- Poster: 2740 × 950, decoded from the MP4 final hold.
- [Recording receipt](RECORDING.json) and [recording source](record.py).

The native Replay control moves through v0–v8, then v8.1 Current, and retains v9+ Future. The v8.1 column contains the AJT, DD, ECC and Q7 main follow-ups, while v8 shows the fixed release. The animation holds the final native state for 5.5 seconds. All 32 current outcome blocks are visible below the four current callouts. The full-width capture uses the actual measured stage, with capture-only CSS to isolate the evolution diagram and version row. All state samples and geometry are in the receipt.

Reproduce with Python Playwright Chromium, ffmpeg and ffprobe from the clone root:

    python3 figures/mathrsi/media/record.py --preview
    python3 figures/mathrsi/media/record.py

Intermediate frames and the decoded GIF last frame remain in ignored .local/evolution-media-v8-1-20261220/. The two READMEs use the new cache parameter.
