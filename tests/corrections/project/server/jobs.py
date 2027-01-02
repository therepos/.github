"""The line each nightly job shows on the office screen."""


def sending(n, total):
    return f"Sending {n} of {total}"


def reminders_done(sent, total, failed):
    if failed:
        return f"Reminders not sent: {failed}"
    return f"Reminders sent: {sent} of {total}"


def backup_done(files, size, seconds):
    return f"Backup finished in {seconds} s: {files} files, {size}"


def import_done(added, skipped):
    return f"{added} patients imported, {skipped} already there"


def program_done(old, new):
    if old == new:
        return f"Already the newest: {new}"
    return f"Updated: {old} to {new}"


def invoices_done(made, last):
    if not made:
        return f"No invoices to make. Last made on {last}"
    return f"Invoices made: {made}"
