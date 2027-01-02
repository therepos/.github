def receipt(payment):
    d = payment["date"]
    return "\n".join(["RECEIPT", f"Paid {payment['amount']:.2f}", f"Date {d.month}/{d.day}/{d.year}"])
