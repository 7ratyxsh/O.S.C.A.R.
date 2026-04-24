from datetime import datetime

def get_time_response():
    now = datetime.now()

    day = now.strftime("%A")
    date = now.strftime("%d %B %Y")
    time = now.strftime("%I:%M %p")

    return f"Today is {day}, {date}. The time is {time}."
