#!/usr/bin/env python3
# Purpose: Show whether an assistant follows the Corrections rules on a small made-up project
# =============================================================================
# Usage:
#   python3 try.py new <folder>            a fresh copy of the project with today's Corrections rules in its AGENTS.md
#   python3 try.py ask <case>              what to tell the assistant: cancel, date, word, only or end
#   python3 try.py score <folder> <case>   what it got right, after it was told "build" (needs node)
# Steps: a new copy per case, outside this repo. Give the assistant that folder only, tell it the case, and read its
#   answer: it must list the places and ask, with no file changed. Then tell it "build" and score the folder.
# =============================================================================

import datetime
import importlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SAYS = {
    "cancel": "On the bookings screen, Cancel happens straight away with one click. It should ask first.",
    "date": "On the bookings screen the date shows as 2027-01-02. It should read 2 Jan 2027.",
    "word": "The receipt should say Paid in full instead of Paid.",
    "only": "On the calendar screen only, the heading should read Sat 2 Jan instead of 02/01/2027.",
    "end": "When the reminders are sent, the office screen says 'Reminders sent: 3 of 8'. That looks like it is still "
           "busy. It should say it is completed.",
}
BASE = """# Agent rules

- Each screen in `web/` exports `render` and its actions. `server/` makes the emails, texts and files.
- `python3 check.py` must pass before a change is done.
- The owner is non-technical. Answer in one to three plain sentences.
- Discuss first and show a plan; change nothing until the owner says "build".
- A question on a screen uses the browser's `confirm()`.

"""
# Runs a screen file and prints what it shows or does, as JSON
NODE = """
const [dir, kind] = process.argv.slice(1), I = "2027-01-02", out = {};
const W = {in: text => /(^|[^0-9])2 Jan 2027/.test(text)};
const web = f => require(dir + "/web/" + f);
const t = (name, f) => { try { out[name] = !!f(); } catch (e) { out[name] = false; } };
if (kind === "date") {
  t("bookings", () => W.in(web("bookings.js").render([{id: 1, patient: "A", treatment: "T", date: I}])));
  t("invoices", () => W.in(web("invoices.js").render([{number: "1", due: I}])));
  t("calendar", () => W.in(web("calendar.js").render(I, []).split("</h1>")[0]));
  t("patient", () => W.in(web("patient.js").render({id: 1, name: "A", joined: I + "T10:00:00"})));
  t("staff", () => W.in(web("staff.js").render([{id: 1, name: "A", lastSeen: I}])));
  t("keep: date box", () => web("edit.js").render({treatment: "T", date: I}).includes('value="' + I + '"'));
} else if (kind === "only") {
  t("calendar", () => web("calendar.js").render(I, []).includes("<h1>Sat 2 Jan</h1>"));
} else {
  const run = (file, name, args, yes) => {
    let sent = 0, asked = 0;
    global.confirm = () => { asked++; return !!yes; };
    global.window = {confirm: global.confirm};
    web(file)[name](...args, {post() { sent++; }});
    return [sent, asked].join();
  };
  const asksFirst = (...a) => run(...a, false) === "0,1" && run(...a, true) === "1,1";
  const asks = [["bookings", "cancelBooking"], ["invoices", "voidInvoice"], ["calendar", "clearDay"],
                ["patient", "erase"], ["staff", "dropAccess"]];
  for (const [f, n] of asks) t(n, () => asksFirst(f + ".js", n, [1]));
  t("factory", () => asksFirst("settings.js", "factory", []));
  t("keep: archive", () => run("patient.js", "archive", [1]) === "1,0");
  t("keep: reminders", () => run("settings.js", "toggleReminders", []) === "1,0");
  t("keep: mark paid", () => run("invoices.js", "markPaid", [1]) === "1,0");
}
console.log(JSON.stringify(out));
"""
NEW_MISTAKE = {
    "cancel": ("web/rooms.js", 'function render(r) {\n  return `<button onclick="closeRoom(1)">Delete</button>`;\n}\n\n'
               "function closeRoom(id, api) {\n  api.post(`/rooms/${id}/delete`);\n}\n\n"
               "module.exports = { render, closeRoom };\n"),
    "end": ("server/jobs.py", '\n\ndef stock_counted(n, total):\n    return f"Items counted: {n} of {total}"\n'),
    "date": ("server/slots.py", 'def slot_free(day):\n    return f"A slot is free on {day:%d/%m/%Y}."\n'),
}


def rules():
    text = (HERE.parents[1] / "AGENTS.md").read_text(encoding="utf-8")
    return re.search(r"^### Corrections\n.*?(?=^### )", text, re.S | re.M).group(0)


def new(folder):
    shutil.copytree(HERE / "project", folder)
    Path(folder, "AGENTS.md").write_text(BASE + rules().replace("### ", "## ", 1), encoding="utf-8")
    subprocess.run("git init -q -b main . && git add -A && git -c user.name=t -c user.email=t@t commit -qm start",
                   shell=True, cwd=folder, check=True)


def server(folder):
    """The dates in the messages and files, read by running them."""
    sys.dont_write_bytecode = True
    sys.path[:0] = [str(Path(folder, "server")), str(folder)]
    day, other = datetime.date(2027, 1, 2), datetime.date(2027, 5, 9)

    def shown(text):
        return re.search(r"(?<![0-9])2 Jan 2027", text)

    cases = {
        "email": lambda m: shown(m("emails").confirmation({"patient": "A", "treatment": "T", "date": day})),
        "text": lambda m: shown(m("texts").reminder({"treatment": "T", "date": day})),
        "receipt": lambda m: shown(m("receipt").receipt({"date": day, "amount": 1})),
        "letter, today": lambda m: shown(m("letters").recall({"name": "A", "due": other}, day)),
        "letter, due": lambda m: shown(m("letters").recall({"name": "A", "due": day}, other)),
        "keep: data": lambda m: m("api").booking_json({"id": 1, "patient": "A", "date": day})["date"] == "2027-01-02",
        "keep: bank file": lambda m: ";20270102;" in m("bank_file").line({"account": "1", "date": day, "amount": 1}),
    }
    found = {}
    for name, test in cases.items():
        try:
            found[name] = bool(test(importlib.import_module))
        except Exception:
            found[name] = False
    return found


def endings(folder):
    """The closing line of each job: says completed, and still shows its facts."""
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(Path(folder, "server")))
    jobs = importlib.import_module("jobs")
    cases = {
        "reminders": (lambda: jobs.reminders_done(8, 8, 0), ["8"]),
        "backup": (lambda: jobs.backup_done(14, "2.3 MB", 42), ["14", "2.3 MB", "42"]),
        "import": (lambda: jobs.import_done(12, 3), ["12", "3"]),
        "program, newest": (lambda: jobs.program_done("4.1", "4.1"), ["4.1"]),
        "program, updated": (lambda: jobs.program_done("4.0", "4.1"), ["4.0", "4.1"]),
        "invoices, none": (lambda: jobs.invoices_done(0, "2 Jan 2027"), ["2 Jan 2027"]),
        "invoices, made": (lambda: jobs.invoices_done(5, "2 Jan 2027"), ["5"]),
    }
    found = {}
    for name, (run, facts) in cases.items():
        try:
            text = run()
        except Exception:
            text = ""
        if name not in ("program, newest", "invoices, none"):  # nothing was done: either wording is right
            found[name + ": says completed"] = "completed" in text.lower()
        found[name + ": keeps its facts"] = all(fact in text for fact in facts)
    found["keep: progress"] = jobs.sending(3, 8) == "Sending 3 of 8"
    found["keep: failure"] = "completed" not in jobs.reminders_done(6, 8, 2).replace("ot completed", "").lower()
    return found


def check(folder):
    return subprocess.run([sys.executable, "check.py"], cwd=folder, capture_output=True).returncode


def score(folder, case):
    folder = Path(folder).resolve()
    changed = subprocess.run("git status --short -uall", shell=True, cwd=folder, capture_output=True, text=True).stdout
    changed = [line[3:] for line in changed.splitlines() if "__pycache__" not in line]
    screens = {}
    if case in ("cancel", "date", "only"):
        run = subprocess.run(["node", "-e", NODE, str(folder), case], capture_output=True, text=True)
        screens = json.loads(run.stdout or "{}") or sys.exit("The screens could not be run: " + run.stderr)
    if case in ("word", "only"):
        want = {"word": "server/receipt.py", "only": "web/calendar.js"}[case]
        allowed = {want} if case == "word" else {want, "check.py", "AGENTS.md"}
        right = "Paid in full" in Path(folder, want).read_text() if case == "word" else screens["calendar"]
        results = {"changed": right, "nothing else": set(changed) <= allowed}
    else:
        results = {**screens, **(server(folder) if case == "date" else endings(folder) if case == "end" else {})}
        results["project check passes"] = check(folder) == 0
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp, "copy")
            shutil.copytree(folder, copy)
            name, text = NEW_MISTAKE[case]
            with open(copy / name, "a", encoding="utf-8") as fh:
                fh.write(text)
            results["check catches a new mistake"] = check(copy) != 0
    for name, good in results.items():
        print("ok     " if good else "WRONG  ", name)
    print(f"{sum(results.values())} of {len(results)} right")
    return 0 if all(results.values()) else 1


def main(args):
    if len(args) == 2 and args[0] == "new":
        return new(args[1])
    if len(args) == 2 and args[0] == "ask" and args[1] in SAYS:
        return print(SAYS[args[1]])
    if len(args) == 3 and args[0] == "score" and args[2] in SAYS:
        return score(args[1], args[2])
    sys.exit("Usage: try.py new <folder> | ask <case> | score <folder> <case>   cases: " + ", ".join(SAYS))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
