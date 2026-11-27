# Claude skills

Three ready-made skills for [Claude Code](https://claude.com/claude-code). They explain complicated things **as pictures**, written for people who are not programmers.

Each skill answers in the language you write in (English by default): ask in English and you get an English picture, ask in Uzbek, Spanish or any other language and the picture comes out in that language. The skills were originally written for Uzbek-speaking users; the instructions and templates are now in English.

| Skill | What it does | Output |
|---|---|---|
| **dodo** | Answers a question the way you would explain it to a child: one sentence, a colourful hand-drawn-style diagram, a real-life example and three lines to remember | PNG image |
| **illustrated-guide** | Turns a rule, a report, an app screen or a work procedure into an illustrated guide you can hand out to staff: numbered sections, a dated worked example, a "That is:" note, a summary | PNG image |
| **system-diagram** | Draws an interactive diagram of a system or process: boxes, connections, step-by-step mode, light / dark theme, PNG export | A single HTML file |

## Examples

### dodo — "What is an exchange rate?"

<img src="docs/dodo-example.png" width="600" alt="dodo example: the exchange rate explained as a hand-drawn picture">

### illustrated-guide — "Returning goods"

<img src="docs/illustrated-guide-example.png" width="600" alt="illustrated-guide example: the rule for returning goods">

### system-diagram — "The path of a shop order"

<img src="docs/system-diagram-example.png" width="800" alt="system-diagram example: diagram of an order's path">

All names, dates and amounts in the examples are made up. Their sources are in `skills/dodo/examples/`, `skills/illustrated-guide/examples/` and `skills/system-diagram/examples/`.

## Installation

Claude Code reads skills from `~/.claude/skills/` (or from a project's `.claude/skills/` if you want them for one project only). Clone the repository and copy the folders inside `skills/` there.

**Windows (PowerShell):**

```powershell
git clone https://github.com/shdr-group/claude-skills.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse claude-skills\skills\* "$HOME\.claude\skills\"
```

**macOS / Linux:**

```bash
git clone https://github.com/shdr-group/claude-skills.git
mkdir -p ~/.claude/skills
cp -r claude-skills/skills/* ~/.claude/skills/
```

If you need only one, copy just that folder (for example `skills/dodo`). Restart Claude Code and the skills appear in the list.

So far the skills have been tested on Windows only.

## Requirements

| | dodo | illustrated-guide | system-diagram |
|---|---|---|---|
| Python 3.10+ | required | required | required |
| Python package | `pillow` | `pillow` | `playwright` |
| Browser | Edge or Chrome / Chromium | Edge or Chrome / Chromium | Chrome or Playwright Chromium |
| Internet | required (font and drawing library) | not required | not required |

```bash
pip install pillow playwright
# If Google Chrome is not installed (needed for system-diagram only):
python -m playwright install chromium
```

If the browser is not in a standard location, pass its path to `dodo` and `illustrated-guide` in the `BROWSER_PATH` environment variable:

```bash
BROWSER_PATH="/usr/bin/chromium" python skills/dodo/scripts/render.py page.html result.png
```

## How to use

Just ask in plain words in Claude Code and the skill starts by itself, for example:

- **dodo:** "What is margin? Explain it with a drawing", "What does API mean? Explain it like I'm five".
- **illustrated-guide:** "Make the goods-return rule into a guide for staff", "How do I read this report? Explain with an example".
- **system-diagram:** "Draw a diagram of how our site is built", "Show where an order goes".

The same requests in another language work too, and the result comes out in that language.

You can also call a skill by name: `/dodo`, `/illustrated-guide`, `/system-diagram`.

Images are saved to `drawings/` and diagrams to `diagrams/` in the current folder by default; say so in your request if you want another place.

## Adapting

- **Colour.** `illustrated-guide` uses a red accent: replace the red codes (`#dc2a44`, `#ee4a5d`, `#c8102e`, `#fdeaed`) in `skills/illustrated-guide/assets/template.html` with your brand colour. For `system-diagram`, change the `--accent` and `accent` values in `skills/system-diagram/assets/template.html`. The `dodo` colours are in `:root` (`--blue`, `--red` …).
- **Logo and company name.** In the `illustrated-guide` template the logo block is commented out — uncomment it and replace `BRAND` with your name. In a `system-diagram` diagram, add `"signature": "Company name"` to the JSON and it appears in the footer and in the exported PNG.
- **Language.** The output follows the user's language automatically (see the "Language" section of each `SKILL.md`). The fixed buttons and legend of `system-diagram` are English by default; for another language the skill adds a `"labels"` object with translations to the JSON. To force one language always, change the "Language" section in each `SKILL.md`.
- **Style.** The templates are deliberately kept uniform, so the reader sees the same layout every time. If you change the look, do it once, in the template itself.

## Third-party components

No third-party font, library or image is bundled in this repository. When opened, the `dodo` template loads from the internet:

- [Rough.js](https://github.com/rough-stuff/rough) 4.6.6 — MIT license (via the jsDelivr CDN);
- the [Caveat](https://fonts.google.com/specimen/Caveat) and [Patrick Hand](https://fonts.google.com/specimen/Patrick+Hand) fonts — SIL Open Font License 1.1 (via Google Fonts).

Without internet the page still opens: shapes are drawn with straight lines and the font falls back to a handwriting-like system font. `illustrated-guide` and `system-diagram` use system fonts only. The Python packages (`pillow` — HPND, `playwright` — Apache 2.0) are installed separately.

## Contributing

If you find a bug or have an improvement, open an issue or send a pull request. Please:

- keep each output in one language and one script (no mixed scripts);
- when a template changes, rebuild the example and update the image in `docs/`;
- when `system-diagram` changes, make sure `python skills/system-diagram/scripts/build.py skills/system-diagram/examples/shop-order.json result.html` runs without warnings;
- do not add real people's names, phone numbers, addresses or company data.

## License

[MIT](LICENSE) — free to use, modify and distribute.
