---
name: dodo
description: "Answers a question as simply as you would explain it to a child and shows it as a colourful, hand-drawn-style picture: one image (PNG, white paper) with a one-sentence answer, a large clear drawing, a real-life example and 3 lines to remember. Use this skill when the user says 'draw it and explain', 'explain simply', 'explain like I'm five', 'show me with a picture', 'draw a diagram of it', 'I don't get it', 'what does this mean', 'how does it work', 'what's the difference', 'why is it like this', or asks about a concept, process, calculation, number or technical thing they don't understand (margin, exchange rate, server, API, tax, how a website works, a report, a contract clause, etc.). Also triggers on the same requests in other languages. Not needed for plain facts (what is today's date, where is a file). For a multi-box diagram of how a site, server, bot or process is built inside, use system-diagram."
---

# Dodo — explain it with a drawing

The user may not be a programmer: a business owner, an accountant, a salesperson, a student. They need a picture they understand at a glance, not a long text. This skill answers any question the same way: first one sentence, then a drawing, then a real-life example.

"Explain it like to a child" means simple, not talking down. Speak to an adult with respect, but without a single unfamiliar word.

## Language

Write every text in the picture (and the short chat reply) in **the language the user writes in**; if it is unclear, use English. Keep the whole picture in that one language and one script, do not mix scripts within one output. Set the page's `<html lang="…">` to that language.

- Short sentences: one idea per sentence.
- No technical words. If one cannot be avoided, explain it in brackets the first time: "server (a computer that is always on)".
- No abbreviations, jargon from another language, code or file paths in the picture.
- No words like "simply", "just", "obviously" — they make a person who did not understand feel awkward.

## Workflow

### 1. Find the correct answer first

Before simplifying, the answer itself must be right. If the question is about the user's own thing (their site, file, report, bot, contract), open the file or the code and look; do not guess. Do not put anything you do not know into the drawing: say "I don't know this part".

### 2. Pick out one main idea

Fit the answer into one sentence. If it does not fit, you do not understand it well enough yet, or the question is really two questions; if it is two, make two drawings. That sentence goes at the very top of the picture, and the drawing shows exactly that sentence.

### 3. Find an example from the user's world

Take the comparison from things they see every day: a shop, a warehouse, a cash desk, a market, a lorry, a notebook, a key and a lock, a queue. "Server" — a shop that stays open at night too; "API" — a warehouse window that hands out only what you ask for; "backup" — a second copy of the notebook kept in another house. Use one comparison and stay with it to the end.

If there are numbers, use the user's own numbers (if they gave any). If not, take round example numbers (100, 80, 20) and write "numbers are for example only" under the drawing.

### 4. Choose the type of drawing

Take one type that fits the idea; do not mix them:

| Kind of question | Drawing |
|---|---|
| "How does it work", "what happens" | Steps in a row with arrows (at most 5 steps) |
| "What's the difference", "which is better" | Two columns side by side, same rows |
| "What is it made of", "where did the money go" | A whole and its parts (a divided rectangle) |
| "Why did this happen" | Cause → effect chain |
| A calculation | Number boxes: A − B = C |
| "When", deadlines | A timeline |
| A repeating process | Steps around a circle |

Rules — with the reason they matter:
- **At most 7 elements.** With more, the eye gets lost; drop the extra ones or split them into a second drawing.
- **1–4 words in each box and, if needed, one big number.** Sentences go under the drawing, not inside it.
- **Large text** — it must be readable on a phone too (do not shrink the template sizes).
- **Lots of colour, but meaningful:** different things in different bright colours, the same thing in the same colour; the result is green.
- **Reads left to right or top to bottom**; arrows do not cross.

### 5. Make the picture

**The result is a picture (PNG).** It is easy to save and to send in a messenger.

**Style: white paper, colourful, hand-drawn, varied shapes.** Marker colours, a handwriting font, hatched fills, curved arrows, a yellow sticky note. Do not do: a flat "office" look; a grid or dark background; all identical rectangles.

`assets/template.html` is a ready-made example ("What is margin?"). Copy it to a temporary folder under a name that fits the topic (`exchange-rate.html`) and replace the content. The style (CSS) and the drawing code are tested — do not touch them, so the user gets used to the same look every time:

1. **Question** — in the user's words, as the heading (`<h1>`). The small label above it ("Question:") is translated too.
2. **One-sentence answer** — its most important words inside `<mark>` (they come out as if highlighted with a yellow marker).
3. **Drawing** — the `SCENE` list in the script (between the `SKILL:` comments). Only this list is replaced; Rough.js makes it look hand-drawn.
4. **Real-life example** — 2–3 sentences (on the yellow note).
5. **Remember** — exactly 3 lines, one sentence each.
6. **To be precise** — one or two sentences on where the comparison is not fully accurate. This part keeps the simplification from turning into a lie; if there is nothing to say, remove the block.

**How to write `SCENE`.** `w`, `h` — the size of the area (width 900, height 360–520). Colours: `blue`, `red`, `green`, `yellow`, `orange`, `purple`, `pink`, `teal`, `ink`.

| Element | Syntax | What for |
|---|---|---|
| Shape | `{t:"node", shape, x,y,w,h, c, title, big, small}` | The main things; `big` — a big number. `x,y` — top-left corner |
| Text | `{t:"text", x,y, s, size, c, anchor}` | Signs (−, =, +), the summary sentence |
| Arrow | `{t:"arrow", from:[x,y], to:[x,y], bend, c}` | Direction; `bend` — curvature (0 = straight, ± switches the side) |
| Wavy line | `{t:"under", x,y,w, c}` | Underlines the summary |
| Star | `{t:"star", x,y,r, c}` | Decoration — at most 2, on the corner of the most important shape |

`shape` types — **use at least 3 different shapes in one drawing**; things of the same kind get the same shape:

| shape | Looks like | Good for | Smallest size (with 3 lines of text) |
|---|---|---|---|
| `rect` | rectangle | the start, a thing, money | 220 × 170 |
| `ellipse` | circle / oval | a result, a person, a step in a cycle | 240 × 200 |
| `hex` | hexagon | a cost, work, a process | 260 × 180 |
| `tag` | label pointing right | "moves on to the next step" | 260 × 170 |
| `diamond` | rhombus | a question or choice ("yes / no") — `title` only, short | 240 × 200 |
| `cloud` | cloud | an idea, a conclusion, "remember" — `title` + `big` | 290 × 170 |

Placement: at least 60 of space between shapes (so a sign or an arrow fits); text must not stick out of a shape — `title` at most 16 characters, `small` at most 20 (words in some languages are long: shorten them or make the shape wider). A different colour for each different thing, `green` for the result, `red` where attention is needed. The summary sentence goes at the bottom of the drawing, `size` 40–44.

**Turning it into an image.** If the user does not name a place, the image is saved to `drawings/` in the current folder, named `<year-month-day> <topic>.png`. The script is in this skill folder's `scripts/`:

```bash
python "<skill folder>/scripts/render.py" "<temporary folder>/exchange-rate.html" "drawings/2026-10-05 Exchange rate.png"
```

The script takes a screenshot of the page in Edge or Chrome at 2x resolution and crops the empty space at the bottom. Requires: Python 3.10+, the `pillow` package, Edge or Chrome (if the browser is not found, pass its path in the `BROWSER_PATH` environment variable). Internet is needed: the handwriting font and the drawing library load from the network (without internet the page still opens, but the font is plainer and the shapes are straight).

**Open the image yourself once** (with `Read`) — the drawing is the main product of this skill: check that no text sticks out of a shape, that no arrow runs over text and that the letters came out in the handwriting font. If something is wrong, fix `SCENE` and render once more.

Then open the image for the user: on Windows `Start-Process "<file.png>"`, on macOS `open "<file.png>"`, on Linux `xdg-open "<file.png>"`.

### 6. A short reply in chat

In the chat, only: the one-sentence answer and the path of the image file. Do not repeat in text what is in the drawing. End with one offer: "Tell me which part is unclear and I'll draw that part separately."

## If the drawing does not help

If the user says "I still don't get it", do not enlarge the same drawing — explain again with a different comparison and a different type of drawing. Ask which part is unclear and make a new picture for that part only.
