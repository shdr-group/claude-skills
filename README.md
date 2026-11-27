# Claude skills in Uzbek

Three ready-made skills for [Claude Code](https://claude.com/claude-code). They explain complicated things **as pictures**: all text in the output is in Uzbek (Latin script), written for people who are not programmers.

The skill instructions (`SKILL.md`) and templates are in Uzbek as well, because that is the language the skills produce. See [Adapting](#adapting) to switch them to another language.

| Skill | What it does | Output |
|---|---|---|
| **dodo** | Answers a question the way you would explain it to a child: one sentence, a colourful hand-drawn-style diagram, a real-life example and three lines to remember | PNG image |
| **qollanma** ("guide") | Turns a rule, a report, an app screen or a work procedure into an illustrated guide you can hand out to staff: numbered sections, a dated worked example, a "That is:" note, a summary | PNG image |
| **ichki-tuzilish** ("internal structure") | Draws an interactive diagram of a system or process: boxes, connections, step-by-step mode, light / dark theme, PNG export | A single HTML file |

## Examples

### dodo — "What is an exchange rate?"

<img src="docs/dodo-namuna.png" width="600" alt="dodo example: the exchange rate explained as a hand-drawn picture">

### qollanma — "Returning goods"

<img src="docs/qollanma-namuna.png" width="600" alt="qollanma example: the rule for returning goods">

### ichki-tuzilish — "The path of a shop order"

<img src="docs/ichki-tuzilish-namuna.png" width="800" alt="ichki-tuzilish example: diagram of an order's path">

All names, dates and amounts in the examples are made up. Their sources are in `skills/dodo/namunalar/`, `skills/qollanma/namunalar/` and `skills/ichki-tuzilish/namunalar/`.

## Installation

Claude Code reads skills from `~/.claude/skills/` (or from a project's `.claude/skills/` if you want them for one project only). Clone the repository and copy the folders inside `skills/` there.

**Windows (PowerShell):**

```powershell
git clone https://github.com/shdr-group/claude-skilllar.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse claude-skilllar\skills\* "$HOME\.claude\skills\"
```

**macOS / Linux:**

```bash
git clone https://github.com/shdr-group/claude-skilllar.git
mkdir -p ~/.claude/skills
cp -r claude-skilllar/skills/* ~/.claude/skills/
```

If you need only one, copy just that folder (for example `skills/dodo`). Restart Claude Code and the skills appear in the list.

So far the skills have been tested on Windows only.

## Requirements

| | dodo | qollanma | ichki-tuzilish |
|---|---|---|---|
| Python 3.10+ | required | required | required |
| Python package | `pillow` | `pillow` | `playwright` |
| Browser | Edge or Chrome / Chromium | Edge or Chrome / Chromium | Chrome or Playwright Chromium |
| Internet | required (font and drawing library) | not required | not required |

```bash
pip install pillow playwright
# If Google Chrome is not installed (needed for ichki-tuzilish only):
python -m playwright install chromium
```

If the browser is not in a standard location, pass its path to `dodo` and `qollanma` in the `BRAUZER` environment variable:

```bash
BRAUZER="/usr/bin/chromium" python skills/dodo/scripts/rasm.py page.html result.png
```

## How to use

Just ask in plain words in Claude Code and the skill starts by itself. The skills are triggered by Uzbek requests, for example:

- **dodo:** «Marja nima, chizib tushuntir» ("What is margin? Explain with a drawing"), «API degani nima? bolaga tushuntirgandek» ("What does API mean? Explain like to a child").
- **qollanma:** «Tovarni qaytarish qoidasini xodimlarga qo'llanma qilib ber» ("Make the goods-return rule into a guide for staff"), «Bu hisobot qanday o'qiladi — misol bilan tushuntir» ("How do I read this report? Explain with an example").
- **ichki-tuzilish:** «Saytimiz qanday tuzilganini sxema qilib chiz» ("Draw a diagram of how our site is built"), «Buyurtma qayerdan qayerga borishini ko'rsat» ("Show where an order goes").

You can also call a skill by name: `/dodo`, `/qollanma`, `/ichki-tuzilish`.

Images are saved to `chizmalar/` and diagrams to `sxemalar/` in the current folder by default; say so in your request if you want another place.

## Adapting

- **Colour.** `qollanma` uses a red accent: replace the red codes (`#dc2a44`, `#ee4a5d`, `#c8102e`, `#fdeaed`) in `skills/qollanma/assets/qolip.html` with your brand colour. For `ichki-tuzilish`, change the `--aksent` and `aksent` values in `skills/ichki-tuzilish/assets/shablon.html`. The `dodo` colours are in `:root` (`--blue`, `--red` …).
- **Logo and company name.** In the `qollanma` template the logo block is commented out — uncomment it and replace `BREND` with your name. In an `ichki-tuzilish` diagram, add `"imzo": "Company name"` to the JSON and it appears in the footer and in the exported PNG.
- **Language.** The instructions (`SKILL.md`) and the template texts are in Uzbek. To switch to another language, change the «Til» ("Language") section in `SKILL.md` and the button and heading texts in the templates. `ichki-tuzilish` treats Cyrillic letters as an error — if you need Cyrillic, remove the «Kirill harfi bor» check from the template.
- **Style.** The templates are deliberately kept uniform, so the reader sees the same layout every time. If you change the look, do it once, in the template itself.

## Third-party components

No third-party font, library or image is bundled in this repository. When opened, the `dodo` template loads from the internet:

- [Rough.js](https://github.com/rough-stuff/rough) 4.6.6 — MIT license (via the jsDelivr CDN);
- the [Caveat](https://fonts.google.com/specimen/Caveat) and [Patrick Hand](https://fonts.google.com/specimen/Patrick+Hand) fonts — SIL Open Font License 1.1 (via Google Fonts).

Without internet the page still opens: shapes are drawn with straight lines and the font falls back to a handwriting-like system font. `qollanma` and `ichki-tuzilish` use system fonts only. The Python packages (`pillow` — HPND, `playwright` — Apache 2.0) are installed separately.

## Contributing

If you find a bug or have an improvement, open an issue or send a pull request. Please:

- keep output texts in clean Uzbek Latin script (no Cyrillic mixed in);
- when a template changes, rebuild the example and update the image in `docs/`;
- when `ichki-tuzilish` changes, make sure `python skills/ichki-tuzilish/scripts/yasash.py skills/ichki-tuzilish/namunalar/buyurtma.json result.html` runs without warnings;
- do not add real people's names, phone numbers, addresses or company data.

## License

[MIT](LICENSE) — free to use, modify and distribute.
