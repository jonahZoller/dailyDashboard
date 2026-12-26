# imports
from datetime import date, datetime, timedelta
import requests, json, recurring_ical_events
from icalendar import Calendar

# Monday to Sunday, in the order date.weekday() numbers them
LETTERS = "MTWRFSU"


def getEvents():
    # sensitive calendar links
    with open("JSON/cals.json", "r") as file:
        config = json.load(file)

    today = date.today()
    # only get the next n days
    end = today + timedelta(days=30)
    events = []

    for source, url in config.items():
        # API request to get the events from the calendar
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        cal = Calendar.from_ical(response.content)

        # collect every date for each event title
        dates = {}
        for item in recurring_ical_events.of(cal).between(today, end):
            day = item.decoded("dtstart")
            if isinstance(day, datetime):
                day = day.astimezone().date()
            title = str(item.get("summary"))
            dates.setdefault(title, set()).add(day)

        # one entry per title: its next date, plus day letters if it repeats
        for title, days in dates.items():
            repeats = ""
            if len(days) > 1:
                weekdays = sorted({d.weekday() for d in days})
                repeats = "".join(LETTERS[n] for n in weekdays)
            events.append((min(days), source, title, repeats))

    return sorted(events)

if __name__ == "__main__":
    # print all the events
    for day, source, title, repeats in getEvents():
        print(day, f"[{source}]", title, repeats)