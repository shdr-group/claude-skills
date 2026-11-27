---
name: illustrated-guide
description: "Explains a rule, a report, an app screen, a contract clause or a work procedure as one illustrated guide (PNG): a red title bar, numbered sections, a worked example with real dates and numbers, a screen mock-up with numbered callouts, a sample table, calculation boxes, 'two cases' side by side (each with a 'That is:' note), tips and a summary. Use this skill when the user says 'make a guide', 'explain it as a guide', 'instruction sheet', 'explain with an example', 'show it step by step', 'a picture to explain this to staff', 'how do I read this report', 'how does this rule work', 'turn these terms into a picture', or needs something explained in an orderly way to hand out to staff or management. Also triggers on the same requests in other languages. To explain one idea with a comparison in a hand-drawn style, use dodo; for a multi-box diagram of how a system is built inside, use system-diagram."
---

# Illustrated guide — explaining step by step, with an example

A guide is one picture that an employee or a manager works from. Its order is always the same: first "what is this", then an example with an exact date and amount, then a plain "That is:" note, and a summary at the end. This skill produces that look the same way every time.

How it differs from dodo: dodo shows one idea through an everyday comparison. A guide shows the rule or the report itself, fully, section by section, and is fit to hand out to staff.

## Language

Write every text in the picture (and the chat reply) in **the language the user writes in**; if it is unclear, use English. Keep the whole guide in that one language and one script, do not mix scripts within one output. Set the page's `<html lang="…">` to that language. The fixed labels in the template ("When is it needed?", "That is:", "Summary:", the footer line) are translated as well.

Short sentences, one idea per sentence. No technical words, foreign jargon or file names in the picture (button names on a screen are the exception — write them exactly as they appear on the screen).

## Workflow

### 1. Read the source first

A guide is a document people act on, so every sentence in it comes from a source: the contract text, the app screen, the site's code, the report file. Nothing is guessed. Where the source has no answer, put "?" and say underneath where it can be found out (for example "visible only in the online account"). When explaining an app screen, write field names exactly as they are on the screen, or the employee will not find them.

### 2. Choose the sections

Every block is ready in `assets/template.html`. Take the ones the topic needs and delete the rest completely — you do not have to fill them all. 3–4 sections per guide: with more, people do not read to the end; if the topic is big, split it into two guides.

| Block | When it is needed |
|---|---|
| Title | Always. The topic as a question or as "… — a guide", with one line of explanation under it |
| 1. What is this + "When is it needed?" | Always |
| 2. Screen mock-up + numbered callouts | When an app or website screen is explained (at most 8 numbers) |
| 3a. Steps line | A sequence in time, a deadline, the path of money or of a document (3–5 steps, with dates) |
| 3b. Coloured ranges | Groups, levels, ranges of days |
| 4. Table + calculation boxes + formula boxes | When a report or a calculation is explained |
| Two cases | "If this / if that", "who may / who may not" |
| Tips | When there are 3 practical tips |
| Summary | Always. 1–2 sentences on the left, one action on the right: "what we do" |

Section numbers run from 1 in order (the numbers in the template are only an example). Colours of the number circles: `num`, `n2` … `n6`.

### Brevity — the most important rule

People do not read a wordy guide to the end. So the default is **short**:

- **3–4 sections**, the whole picture one or two screens (up to 2,500 pixels high). If it comes out longer, cut it, or split it in two.
- **At most one short sentence per box** (up to 8 words). Colour, numbers and the example do the explaining, not text.
- A guide answers **one question** ("Whom do we call today?"). Everything that does not serve that question (how it is calculated, settings, exceptions, extra tips) is dropped.
- Note lines (`note`) — at most one. "That is:" only where the rule itself is not obvious.
- A full, detailed version only when the user asks for it ("make it complete").

### 3. The example — the heart of the guide

There is no guide without an example.
- **An exact date and an exact amount:** not "after a few days" but "after 10:00 on 20.11.2026". Write dates and numbers in the format usual for the user's language.
- **One example all the way through:** the yellow cells in the table, the calculation boxes and the formula show the same numbers. Add them up yourself — if a total is wrong, the guide loses trust.
- **Whose numbers:** real numbers only if it is used internally; if it is handed out to staff or outside, invented names and round numbers, with "Names and amounts are examples" at the bottom. Real customers' names, phone numbers and debts never go into a picture that is handed out.
- **"That is:"** — under each rule, one sentence on "what this means for you".

### Colours

The template has a red accent: the title, section numbers, lines and buttons are red; text and dark areas are graphite; plain boxes are warm light grey. Meaning colours are separate: green — a good result, a pale pink box and ✕ — a bad case, yellow — a warning. Do not mix colours within one guide.

To switch to your own brand colour, replace the red codes in the template (`#dc2a44`, `#ee4a5d`, `#c8102e`, `#fdeaed`) once and keep the changed template — then every guide comes out the same.

### Logo

The logo block on the left of the title is commented out in the template (not visible). If the user asks for their company name, uncomment it and write a short name instead of `BRAND`. Otherwise leave it out. The bottom `foot` line holds only the date and the "for example" note; the company name only if asked.

### 4. Make the picture

Copy the template to a temporary folder under the topic's name and replace the contents of `<body>`. Do not touch the style (`<style>`): the look must be the same every time. The template works without internet (it uses system fonts).

If the user does not name a place, the image is saved to `drawings/` in the current folder. The script is in this skill folder's `scripts/`:

```bash
python "<skill folder>/scripts/render.py" "<temporary folder>/topic.html" "drawings/<year-month-day> <topic> guide.png" --max-height 6000
```

Requires: Python 3.10+, the `pillow` package, Edge or Chrome (if the browser is not found, pass its path in the `BROWSER_PATH` environment variable). The background must stay white — that is how the script crops the empty space at the bottom. If the image is longer than 6000 pixels, the script warns; then split the guide in two.

**Open the image yourself** (`Read`; if it is long, crop it into pieces): check that no text sticks out of a box, that the table fits and that the numbers agree. Longer words in some languages can overflow a box — shorten the text. If something is wrong, fix it and render again. Then open it for the user: on Windows `Start-Process "<file.png>"`, on macOS `open`, on Linux `xdg-open`.

### 5. A short reply in chat

In the chat: the topic in one sentence, the path of the image and what was not found in the source (the places left as "?"). Do not repeat the picture's text in the chat. Sending it to a group or to staff — only after the user says "send it".
