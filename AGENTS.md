# For AI agents working in this repository

This repository holds the Covenant Canvas and a conversational skill for using it with founders.

If a person asks you to work through the Rebuild Covenant, the five promises or the Covenant Canvas with them:

1. Read `skill/covenant-canvas/SKILL.md` in full, then `skill/covenant-canvas/references/principles.md` and `skill/covenant-canvas/references/canvas-format.md`.
2. Follow SKILL.md as written. It describes a conversation, not a form.
3. Keep the canvas in a `<service>.canvas.md` file and build the printable page with:
   `python3 skill/covenant-canvas/scripts/build_canvas.py <service>.canvas.md`
   The script needs Python 3 and nothing else.
4. If you cannot read files or run code, use `prompt/covenant-canvas-prompt.md`, which holds the same instructions in one file.

Do not edit `skill/covenant-canvas/assets/canvas.html` by hand: it is generated from the canvas PDF.
