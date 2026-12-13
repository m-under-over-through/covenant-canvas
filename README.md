# The Covenant Canvas

A workshop canvas and an AI skill for founders and product teams who want to work out if and how the Rebuild Covenant fits their service.

The Covenant is five promises for life-enriching social networks:

1. No hidden agendas
2. You stay in charge
3. We win when you do
4. Kind by design
5. Your memory is yours

They come from "Principles for life-enriching social networks" (Principles v0.7), presented at Rebuild 3 in Paris, December 2026. This is a workshop draft.

## What is here

| Path | What it is |
|---|---|
| `canvas/covenant-canvas-v0.2.pdf` | The canvas, A2 landscape. Print it large and fill it with your team. |
| `skill/covenant-canvas/` | The skill: instructions for an AI assistant, the principles in short, the canvas file format, and a script that draws a filled canvas. |
| `dist/covenant-canvas.skill` | The same skill packaged as one file. |
| `prompt/covenant-canvas-prompt.md` | The same instructions in a single file, for any assistant. |
| `AGENTS.md` | Pointers for AI coding agents that open this repository. |

## Two ways to use it

**Canvas first.** Print the PDF, fill it with your team, then give a photo or your typed notes to an assistant running the skill. It helps you make the vague parts specific.

**Conversation first.** Start with the assistant. It asks about your service, your business model and your numbers, puts "what would happen if" questions to you, and fills the canvas from what you say. You can print the result or save it as a PDF.

In both, the words on the canvas are yours. Anything the assistant proposes is tagged "suggested" until you take it.

## Using the skill with different assistants

- **Assistants that support skill folders or `.skill` files** (for example Claude): install `dist/covenant-canvas.skill`, or add the `skill/covenant-canvas/` folder as a skill.
- **Coding agents that can read this repository and run Python:** point them at `AGENTS.md`.
- **Any other chat assistant:** paste `prompt/covenant-canvas-prompt.md` as the system prompt or first message. The assistant keeps the canvas as text; you can turn that text into the printable page with the script below.

## Drawing a canvas yourself

The script needs Python 3 and nothing else.

```
python3 skill/covenant-canvas/scripts/build_canvas.py my-service.canvas.md
python3 skill/covenant-canvas/scripts/build_canvas.py --blank -o canvas.html
```

It writes one HTML page that opens in any browser and prints on one A2 landscape sheet (for A3, print with "fit to page"). `skill/covenant-canvas/references/example.canvas.md` shows the text format with an invented service.

## What this is not

A filled canvas is a team's own reading of where it stands. It is not an audit, not legal advice, and it does not make a service compliant with any law or entitled to any mark.

## Licence

The canvas is adapted from the Business Model Canvas by Strategyzer AG (strategyzer.com), licensed under CC BY-SA 3.0, and is shared under the same licence, as printed on it.

The licence for the skill and for the principles text it summarises has not been set yet. Until it is, please ask before reusing them beyond trying them out.

## Contact

Comments and corrections: team@rebuild.net
