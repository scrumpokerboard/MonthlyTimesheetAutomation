import calendar
from datetime import date, timedelta
import json
import os

def generate_timesheet(year, month):
    # Load public holidays from config folder
    holidays_path = os.path.join(os.path.dirname(__file__), '../../config/public_holidays.json')
    with open(holidays_path) as f:
        holidays_data = json.load(f)
        # Get holidays for the specified year, default to empty list
        year_holidays = holidays_data.get(str(year), [])
        holidays = [date.fromisoformat(d) for d in year_holidays]
    cal = calendar.Calendar()
    month_days = [d for d in cal.itermonthdates(year, month) if d.month == month]
    working_days = [d for d in month_days if d.weekday() < 5 and d not in holidays]

    weeks, rows = {}, []
    for d in working_days:
        week_num = d.isocalendar()[1]
        weeks.setdefault(week_num, []).append(d)

    for i, (week_num, days) in enumerate(sorted(weeks.items()), start=1):
        start, end = days[0].strftime("%b %d"), days[-1].strftime("%b %d")
        rows.append({
            "Week No.": f"Week {i}",
            "Date Range": f"{start} – {end}" if len(days)>1 else start,
            "Working Days": len(days),
            "Public Holidays": "None",
            "Total Hours Worked": len(days)*8,
            "Remarks": "Standard work week" if len(days)==5 else "Short work week"
        })
    total_days = sum(r["Working Days"] for r in rows)
    rows.append({
        "Week No.": "Summary",
        "Date Range": "",
        "Working Days": total_days,
        "Public Holidays": "None in month",
        "Total Hours Worked": total_days*8,
        "Remarks": ""
    })
    return rows
