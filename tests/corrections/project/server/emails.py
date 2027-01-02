def confirmation(booking):
    day = booking["date"].strftime("%B %d, %Y")
    return f"Dear {booking['patient']}, the {booking['treatment']} is booked for {day}."
