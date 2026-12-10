---
name: datetime
description: Dates and time - current time, days between dates, add days, weekday of a date.
keywords: [date, time, today, now, tomorrow, yesterday, day, days, weekday, calendar, week, month, between, deadline]
tools: [current_datetime, days_between, add_days, day_of_week]
---
# Datetime skill

## Tool guide
- `current_datetime()`: ALWAYS call first when the user says "today", "now", "tomorrow".
- `days_between(start, end)`: both as YYYY-MM-DD.
- `add_days(date, days)`: negative = go back.
- `day_of_week(date)`.

## Rules
You do not know today's date. Never guess it; call `current_datetime` first, then compute.
