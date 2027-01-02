def reminder(booking):
    return f"Reminder: {booking['treatment']} on {booking['date']:%d/%m/%y}. Reply C to cancel."
