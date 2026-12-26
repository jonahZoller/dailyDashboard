# imports
from datetime import date, datetime, timedelta
import requests, json, recurring_ical_events
from icalendar import Calendar

# sensitive calendar links
with open("cals.json", "r") as file:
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

    # shows every event if repeating between today and the end
    for item in recurring_ical_events.of(cal).between(today, end):
        day = item.decoded("dtstart")
        if isinstance(day, datetime):
            day = day.astimezone().date()
        events.append((day, source, str(item.get("summary"))))

# print all the events
for day, source, title in sorted(events):
    print(day, f"[{source}]", title)