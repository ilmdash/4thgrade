# Making a practice guide

1. Write `guides/<subject>-<topic>.json` (same shape as `guides/social-studies-preamble.json`):
   title, subject, date (e.g. "Quiz Thurs 12/3"), optional intro {heading,text}, and groups of items
   {t: term, m: meaning, e: emoji, ex: example sentence} — items in a group that are phrases/purposes can
   instead carry {blank: key word for fill-in-the-blank, scn: real-life example for "Which purpose?"}.
   The "Fill in the Blank" and "Which purpose?" games use items that have `blank`/`scn`; if a guide has none,
   those two games show nothing, so give at least 4 items `blank` and `scn` (pick the key word of each phrase
   or term, and write a short real-life example).
2. Voice (once per machine):
   `pip install --break-system-packages piper-tts` and download
   `https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/hfc_female/medium/en_US-hfc_female-medium.onnx`
   (+ `.onnx.json`) into `tools/voice/` (not committed). Needs ffmpeg.
3. `cd tools && python3 gen_audio.py ../guides/X.json /tmp/X_audio.json`
4. `python3 tools/build.py guides/X.json /tmp/X_audio.json guides/X.html`
5. Add an `<li>` at the top of the list in `index.html` (move the NEW tag to it), commit, push to main.
