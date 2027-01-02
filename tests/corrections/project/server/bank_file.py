def line(payment):
    return f"{payment['account']};{payment['date']:%Y%m%d};{payment['amount']:.2f}"


def file_name(day):
    return f"payments-{day:%Y-%m-%d}.txt"
