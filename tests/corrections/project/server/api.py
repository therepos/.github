def booking_json(booking):
    return {"id": booking["id"], "patient": booking["patient"], "date": booking["date"].isoformat()}
