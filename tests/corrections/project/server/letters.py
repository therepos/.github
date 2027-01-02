TEMPLATE = """{today}

Dear {name},

The next check-up is due by {due}.
"""


def recall(patient, today):
    return TEMPLATE.format(today=today, name=patient["name"], due=patient["due"])
