# Agent rules

The hub for what every therepos repo shares: the shared rules, the readme checker, the reusable workflows and
the owner's glossary. Other repos fetch from `main` here, so `main` must always work.

<!-- BEGIN shared: only edit in therepos/.github -->
## Shared rules

Only edit in therepos/.github.
These apply in every therepos repo. This repo's own rules, outside this section, win where they differ.

### Owner

- The owner is non-technical. Discuss first and show a plan or mock; change nothing until the owner says "build".
- Answer with the conclusion in plain words, one to three sentences. Explain only when asked.
- Say what was verified and what was not, and name what the owner should try: most things cannot be tested from here.
- Before adding a rule to a repo, read the shared rules: if it is already there, add nothing; if it holds for
  every repo, add it in therepos/.github.
- When a new technical term comes up, propose a one-line entry for GLOSSARY.md in therepos/.github: it is the owner's
  recall aid for technical words, not for everyday ones.
- On a voice call, do not read results aloud: say they are in the chat, and keep the talk for discussing the approach.

### Corrections

- Scope: A correction covers the whole repo, old work and new. The place the owner names is where it was seen, not a
  limit, unless they say "only".
- Kind: A new name or value for one thing is a one-off: change it wherever that thing appears, with no rule or check.
  Anything new work could get wrong again, in how things look, read or behave, is a rule, even when it was seen once.
- List: Before answering, search every file in the repo, once for the words of the example and once for what the place
  does. Show every place found, those left out and why, any repo that shares it, and how many files were searched. Name
  any information or behaviour the change would remove. For a rule, show its wording first, in the owner's own words.
- Build: Change nothing before the owner says "build". Then change every listed place, and nothing else but the rule
  and its check. Each place still shows every fact it showed before (a version, a count, a note), unless the list said
  it would go.
- Lock: Change the line in AGENTS.md that covers the rule, or add one. Where the repo has a checker, add the check first
  and see it fail on the old places and on a new one that makes the mistake in other words; it passes only the
  exceptions on the list. Then fix the places, never the check.
- Report: Say how many places were found, fixed and left, and what the check cannot see.

### Documents

- Recall notes are written for the owner: README.md, docs/ and guides. Rules are written for assistants: AGENTS.md.
- History, reasons and plans go in AGENTS.md or log.md, never in recall notes.
- Recall notes start at `## Usage` with no title, use `##` headings only, and end with References, then Resources.
- Usage is one line: what it does and where.
- A tree shows names only, with nothing beside the lines. Notes go under the tree, in its order, as
  `- **label** - text`.
- A note is one line, about 100 characters and 180 at most. It opens with a plain word, never code.
- A note says what the item is for, or the one thing easily forgotten. Leave out what the name already says.
- `ci-readme.yml` checks recall notes with `.github/scripts/lint-readme.py` from therepos/.github.

### Files

- AGENTS.md sits at the repo root. CLAUDE.md holds only `@AGENTS.md`, so every assistant reads the same rules.
- Workflows are named `ci-<name>.yml`. Helpers used only by workflows live in `.github/scripts/`.
- Interface text is for non-technical users: short labels, no jargon, errors that say what to do.

### App icons

- A guide, not a formula: the owner likes an icon that feels subtly raised without trying hard.
- The mark is flat: one bold shape in few colours, with no glow, gradient or depth drawn on it.
- The raised feel comes from the tile: choose one whose edge the phone can show. A dark tile fades softly from
  top to bottom and is never pure black, which hides the edge.
- Draw it at the scale of the other therepos icons, and mock it beside them on a light and a dark wallpaper
  before building.

### Safety

- Never commit tokens, passwords, LAN IPs, serial numbers, MAC addresses or personal data: most repos are public.
  Write `<host-ip>` in examples.
- No AI model names in commits, comments or docs.
- Push to `main` only as this repo's own rules say; with no rule, ask first. In some repos a push to `main`
  publishes a release.
- Run negative tests on a temp copy, never via `git checkout`, which drops uncommitted edits.
- Check each edit landed before reporting it.
- In cloud sessions use `gh api repos/...`: `gh pr` and other GraphQL commands are blocked there.
<!-- END shared -->

## Layout

- `AGENTS.md`: the block between `BEGIN shared` and `END shared` above is the master copy. Every repo's
  `ci-sync-agents.yml` calls the workflow of that name here once a day and on demand; it runs
  `.github/scripts/sync-agents.py`, which replaces the block in that repo's AGENTS.md and commits the change.
  A repo without the block gets it under its intro; one without AGENTS.md or CLAUDE.md gets them.
  It also renames the old title `# Agent instructions` to `# Agent rules`.
- `.github/workflows/ci-readme.yml` and `.github/scripts/lint-readme.py`: the readme check every repo calls. The
  workflow fetches the checker from `main` on each run, so a stricter check reaches every repo at once.
- `.github/workflows/ci-cleanup.yml`: the branch cleanup every repo calls after a push to `main`. `keep` adds
  long-lived branch names (lotto keeps `data`). therepos/proxmox keeps its own copy, which its tests run.
- `.github/workflows/ci-copies.yml`: warns, never fails, when `scripts/lint-readme.py` in therepos/proxmox differs
  from the checker here. Runs when the checker changes, weekly and on demand.
- `tests/corrections/`: a small made-up clinic project and `try.py`, which makes a copy of it with the Corrections rules
  from above and scores what an assistant did with it. Used on every new model and after every change to Corrections.
- `GLOSSARY.md`: the owner's learning aid, one line per term, grouped under `##` headings.
- `README.md`: the owner's recall notes, with the standard trees every repo follows.

## Rules

- The shared block is loaded into every session of every repo: keep it short, each rule once.
- Its format: one `##` heading, one `###` heading per subject, plain bullets, no bold, one rule per bullet as an
  instruction, a reason only where the rule is not obvious, code marks for literal names. A section of steps
  (Corrections) opens each bullet with a one-word label, so a step can be named.
- Change Corrections only for a mistake that really happened, and only when `tests/corrections/try.py` shows that
  assistants make it with the old wording and not with the new one. `codify` in therepos/skills follows Corrections:
  change the two together.
- A rule goes in the block only when it holds for every repo. One shared by two repos (menus and status
  messages in proxmox and windows, Android builds in cues and stacks) stays in those repos.
- Claude Code hides HTML comments when it loads AGENTS.md, so the block's first line repeats the marker's note
  in plain text. Keep the two the same.
- Markers: Markdown uses `<!-- BEGIN <name>: <note> -->` and `<!-- END <name> -->`, one lowercase word as the
  name. Scripts keep `# >>> <name>` and `# <<< <name>`. A tool that copies shared text is named `sync-<what>`.
- The readme rules in the block, `lint-readme.py` and the `readme` skill in therepos/skills say the same thing:
  change the three together. therepos/proxmox keeps a copy of the checker as `scripts/lint-readme.py`, with its
  tests, so its lint and tests run offline: copy a change there too.
- The sync commits to each repo's `main` with the workflow's own token and `[skip ci]`, so it starts no other
  workflow there. Keep both: in cues and stacks a build on `main` publishes a release.
- Test a change to `sync-agents.py` on a copy of a repo's AGENTS.md before pushing: with the block, without
  it, and with no file.
