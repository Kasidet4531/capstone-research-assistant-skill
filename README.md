# Capstone Research Assistant

Turn an engineering project into a research question, a defensible experiment and a paper whose claims can be traced to evidence. Start with a project report, a technical design, a few papers or a set of test results. You can also use a single guide to check one paragraph or prepare for a defense.

**Public Beta 2.1.0. English is the default.** Ask for Thai or a Thai–English manuscript when needed. The Markdown guides work on their own. The optional Python tools create Word drafts and check documents locally.

[Try a prompt](#try-a-prompt) · [Set up your assistant](#set-up-your-assistant) · [Use the document tools](#use-the-document-tools) · [License](#license-and-credit)

## What you can do

| Start with | Ask for | What you get |
|---|---|---|
| An internship or team project | Identify my contribution and a question I can test | A [project brief](assets/project-brief.md) with alternatives, boundaries and measurable objectives |
| A design decision | Find relevant studies and assess the methods | A [literature matrix](assets/literature-matrix.md) with source locations, conflicting findings, applicability and verified ranking details where available |
| A prototype or simulation | Plan a fair comparison | A [test plan](references/experiment-design.md) with a baseline, independent units, controls, failure cases and acceptance criteria |
| Logs, measurements or a spreadsheet | Check which claims the data support | An [evidence matrix](assets/evidence-matrix.md) linking each claim to a record, calculation, caveat and next check |
| A report or manuscript | Draft or revise a paper | An [editable Word template](assets/article-template.docx), a [Markdown outline](assets/article-template.md) and guidance on exhibits and citations |
| A draft ready for review | Challenge the strongest claim | A [prioritized review](references/reviewer-checklist.md) and a defense rehearsal with one question at a time |

## Try a prompt

> My simulation records the time from sending a command to queue entry. Can I claim that the machine responded within 12 ms? Rewrite the claim and propose the missing measurement.

A useful answer identifies the measured interval, limits the claim to simulated queue entry and asks for a synchronized record of the physical response. It leaves the actual response time open.

> Use only the three papers I supplied. Compare their baselines, units and operating conditions. Show which results I can compare and which experiment would settle the disagreement.

> Prepare an English paper with Thai and English abstracts. Trace every numerical result to the supplied table and flag missing evidence before drafting.

## Set up your assistant

The package follows the [Agent Skills](https://agentskills.io/specification) layout. The host supplies the chat model, permissions, tools and any billing. No provider key belongs in the skill. Search, full-text access and script execution depend on the host and the access you grant.

### Get a clean copy

Download `capstone-research-assistant-v2.1.0.zip` from the [v2.1.0 release](https://github.com/Kasidet4531/capstone-research-assistant-skill/releases/tag/v2.1.0). The release includes a SHA-256 checksum. No GitHub login is required for the public download. Run these commands in a fresh directory on macOS or Linux:

```sh
curl -fLO https://github.com/Kasidet4531/capstone-research-assistant-skill/releases/download/v2.1.0/capstone-research-assistant-v2.1.0.zip
curl -fLO https://github.com/Kasidet4531/capstone-research-assistant-skill/releases/download/v2.1.0/SHA256SUMS.txt
shasum -a 256 -c SHA256SUMS.txt
unzip -q capstone-research-assistant-v2.1.0.zip
```

On Windows, download both files and verify the ZIP with `Get-FileHash -Algorithm SHA256` before extracting it. This skill is a standalone package, not a published plugin in an app marketplace.

Keep the entire extracted folder together. Its top level must contain [SKILL.md](SKILL.md). For local installation, copy that folder into **one** parent directory from the table. Back up an existing copy outside skill discovery paths before replacing it. Avoid nesting two folders with the same name.

### Local agents

| Host | Parent directory | How to start |
|---|---|---|
| [OpenAI Codex](https://developers.openai.com/codex/skills/) | `~/.codex/skills/` for the tested Mac setup, or `.agents/skills/` in a project | Start a new turn, type `$capstone-research-assistant` and add your task. Use `/skills` in the CLI to check discovery. |
| [Anthropic Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` or project `.claude/skills/` | Run `/capstone-research-assistant` followed by your question. |
| [Google Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.gemini/skills/` or project `.gemini/skills/` | Run `/skills reload`, then `/skills list`. Ask Gemini to use the skill and review the activation request. |
| [GitHub Copilot](https://docs.github.com/en/copilot/reference/customization-cheat-sheet) | Project `.github/skills/` or personal `~/.copilot/skills/` | Open the project in a client with agent skills enabled and ask the agent to use Capstone Research Assistant for the sample task. |
| [Cursor-compatible agents](https://cursor.com/docs/context/skills) | Project `.cursor/skills/` | Open the workspace, check the agent's skills list and request the skill by name. |

For example, on a Mac with no prior Codex installation of this skill, run these commands from the directory containing the extracted folder.

```sh
mkdir -p "$HOME/.codex/skills"
test ! -e "$HOME/.codex/skills/capstone-research-assistant" &&
  cp -R capstone-research-assistant "$HOME/.codex/skills/"
```

### Hosted assistants and local models

Uploading a package sends its contents to the selected provider. Check your rights and workspace policy first. Keep unpublished manuscripts, private logs, credentials and restricted source material out of the skill archive.

- **[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)** — In an eligible workspace, open **Plugins → Skills → Add → Upload from your computer**. Select the skill package, review the scan and [select the installed skill](https://learn.chatgpt.com/docs/build-skills) with `@` in a new chat.
- **[Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)** — Enable code execution and file creation if required. Open **Plugins → Add → Upload plugin** and choose the ZIP. In the older layout use **Customize → Skills → Upload a skill**. Enable it and ask for a manuscript review.
- **[Gemini web](https://support.google.com/gemini/answer/15235603?hl=en)** — For a manual Gem, use the instructions below the front matter in `SKILL.md`. Add the relevant guides as knowledge files if permitted. Run local document checks separately.
- **[Ollama](https://docs.ollama.com/api/chat) or a custom chat client** — Have the client load the instructions and the relevant guide into the chat context, then send the user's task. Provide files and authorized tools separately. A text embedding model can retrieve passages. A chat model is needed to draft or review the paper.

**Compatibility.** Codex discovery, instruction loading and helper scripts were tested on macOS. The other setup paths follow the linked provider documentation and have not been tested in those accounts. If the skill does not appear, check the exact folder name, location, permissions and availability of skills in your client.

## Use the document tools

From the extracted skill root, create a separate environment with Python 3.10 or later.

```sh
python3 -m venv ../capstone-venv
. ../capstone-venv/bin/activate
python -m pip install 'python-docx>=1,<2' defusedxml pypdf
python -m unittest discover -s tests -v
```

Create the working folder with `mkdir -p ../work`. Save the [English JSON example](references/course-template.md#minimum-english-example) as `../work/article.json`. Use a new output name each time.

```sh
python scripts/fill_article.py ../work/article.json ../work/draft.docx
# Export the Word draft to ../work/draft.pdf in Word or LibreOffice.
python scripts/check_delivery.py ../work/draft.docx ../work/draft.pdf
```

- For bilingual work, supply the three Thai fields described in the [field guide](references/course-template.md). Run `python scripts/check_abstracts.py ../work/article.json` to compare numbers and units. A match still requires a meaning check.
- For anonymous review, omit author and affiliation fields and append `--anonymous` to the delivery command. It flags metadata without removing it.
- Install Pillow for figures. PyThaiNLP and a local dictionary are optional for Thai word wrapping. Inspect every page, including captions, tables, fonts and embedded content.

The checkers return 0 for no detected issue, 1 for a finding to review and 2 for invalid input or an incomplete inspection. A clean check cannot certify research claims, layout or anonymity. Keep the final submission requirements and the author's own judgment in control.

## License and credit

Copyright 2026 Kasidet Watthanaphonphairot. His original contributions are available under the [Apache License, Version 2.0](LICENSE) as described in the license-scope document, including original contributions from earlier versions.

See [License scope and history](LICENSING.md) for the effective date and third-party exclusions. This public repository begins with a clean V2.1.0 snapshot and does not distribute the predecessor repository’s history. The replacement Word template introduced in V2 is covered. See [NOTICE](NOTICE) for attribution and [CITATION.cff](CITATION.cff) for citation details.
