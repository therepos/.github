## Usage

Holds what every therepos repo shares: rules for assistants, the readme check and the glossary.

## Structure

```
.github/
├── .github/
│   ├── workflows/
│   │   ├── ci-cleanup.yml
│   │   ├── ci-copies.yml
│   │   ├── ci-readme.yml
│   │   └── ci-sync-agents.yml
│   └── scripts/
│       ├── lint-readme.py
│       └── sync-agents.py
├── tests/
│   └── corrections/
│       ├── project/
│       └── try.py
├── AGENTS.md
├── CLAUDE.md
├── GLOSSARY.md
└── README.md
```

- **workflows** - the jobs other repos call: the readme check, the branch cleanup and the daily fetch of the shared rules.
  - **ci-cleanup** - deletes branches already merged into main; never one with unmerged work.
  - **ci-copies** - warns when the copy of the readme checker kept in proxmox differs from the one here.
- **scripts** - the readme checker, and the helper that swaps the shared block in a repo's AGENTS.md.
- **corrections** - a made-up project to try on a new AI model: does one correction get fixed everywhere, and only there.
- **AGENTS** - the master copy of the shared rules sits between its two markers; edit them only here.
- **GLOSSARY** - one line per term, added to as new terms come up.

## Repo

```
repo/
├── .github/
│   ├── workflows/
│   │   ├── ci-<name>.yml
│   │   ├── ci-cleanup.yml
│   │   ├── ci-readme.yml
│   │   └── ci-sync-agents.yml
│   └── scripts/
├── AGENTS.md
├── CLAUDE.md
└── README.md
```

- **workflows** - automated jobs, always named with ci in front.
  - **ci-cleanup** - deletes merged branches after every push to main.
  - **ci-readme** - checks the readme against the format of this one.
  - **ci-sync-agents** - fetches the shared rules once a day; run it by hand to fetch now.
- **scripts** - helpers used only by workflows.
- **AGENTS** - rules for assistants: the shared block, then the repo's own.
- **CLAUDE** - one line that points Claude Code to the rules.
- **README** - recall notes in this format.

## Plugin

```
plugin-name/
├── .claude-plugin/
│   └── plugin.json
├── skills/
├── commands/
├── agents/
└── hooks/
```

- **plugin.json** - identity card. Plugins work in Claude Code only.
- **skills** - manual: know-how opened when the task needs it.
- **commands** - button: runs when its name is typed after a slash.
- **agents** - colleague: a separate helper that reports back.
- **hooks** - automatic rule: when one thing happens, do another.

## Marketplace

```
repo/
├── .claude-plugin/
│   └── marketplace.json
└── plugins/
    ├── plugin-one/
    └── plugin-two/
```

- **marketplace.json** - catalogue of the plugins in the repo.

## References

- [Glossary](GLOSSARY.md)
