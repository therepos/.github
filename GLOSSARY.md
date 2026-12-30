## Repo layout

- **project structure** - how a repo's folders are arranged.
- **convention over configuration** - tools find things by folder name, not by a settings list.
- **reserved name** - a folder or file a tool looks for by exact name, such as `.github` or `AGENTS.md`.
- **manifest** - identity card file, such as `plugin.json`.
- **monorepo** - one repo holding many self-contained units, such as `apps/...`.
- **template repository** - a repo that new repos are copied from, whole.
- **scaffold** - the same idea as a template, made by a command-line tool instead of GitHub.
- **schema** - the shape data must take: which fields, which types. Not a folder layout.
- **glossary** - this file: one line per term.

## GitHub

- **.github folder** - a repo's corner for GitHub: workflows, issue forms, review rules.
- **.github repo** - an account's shared corner: profile page, defaults for every repo, starter workflows.
- **organisation** - an account for a group; its page shows Overview, Repositories, People.
- **workflow** - an automated job GitHub runs, one file in `.github/workflows`.
- **reusable workflow** - a workflow other repos call, so the steps live in one place.
- **GitHub Actions** - the GitHub service that runs workflows.
- **GitHub Pages** - the GitHub service that publishes a repo as a website.
- **secret** - a password or key stored in a repo's settings, readable only by its workflows.
- **token** - a key that lets a program act on GitHub for you, within set limits.

## Git

- **branch** - a separate line of work; `main` is the one that counts.
- **commit** - one saved change, with a message.
- **push** - send commits to GitHub. **pull** or **fetch** - bring them down.
- **merge** - bring one branch's changes into another.
- **fast-forward** - a merge where `main` simply moves up to the branch, nothing to combine.
- **pull request** - a proposal to merge a branch, with room for review.
- **release** - a published version with files to download, such as an APK.
- **[skip ci]** - words in a commit message that stop workflows running for it.

## Checks

- **CI** - continuous integration: every change is built and tested automatically.
- **lint** - a check of style and rules, not of whether it works.
- **unit test** - a test of one small piece of logic by itself.
- **emulator** - a pretend phone on a computer, used to test an app.
- **policy** - a checklist a reviewer judges against.

## Assistants

- **AGENTS.md** - a repo's rules for any coding assistant.
- **CLAUDE.md** - the same for Claude Code; ours just points to `AGENTS.md`.
- **skill** - manual. Know-how Claude opens when the task needs it.
- **command** - button. Runs when you type `/name`.
- **agent** - colleague. A separate helper that reports back.
- **hook** - automatic rule. When X happens, do Y.
- **plugin** - a package of skills, commands, agents and hooks for Claude Code.
- **marketplace** - a catalogue of plugins.

## Sharing across repos

- **hub** - the one repo the others take shared files from; ours is `therepos/.github`.
- **master copy** - the one place a shared file is edited.
- **sync** - keep copies the same as the master copy.
- **fetch model** - each repo collects the master copy for itself. No token when the source is public.
- **push model** - the centre writes into each repo. Needs a token.
- **marked block** - the part of a file between two markers that a sync replaces; the rest is left alone.
