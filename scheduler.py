import datetime
from generate_timesheet import generate_timesheet
from email_sender import send_email
import json

def is_last_working_day(year, month):
    import calendar
    cal = calendar.Calendar()
    month_days = [d for d in cal.itermonthdates(year, month) if d.month == month]
    workdays = [d for d in month_days if d.weekday()<5]
    return datetime.date.today() == workdays[-1]

def format_table(rows):
    table = """| Week No. | Date Range | Working Days | Public Holidays | Total Hours Worked | Remarks |
|-----------|------------|--------------|-----------------|-------------------|--------|
"""
    for r in rows:
        table += f"| {r['Week No.']} | {r['Date Range']} | {r['Working Days']} | {r['Public Holidays']} | {r['Total Hours Worked']} hrs | {r['Remarks']} |\n"
    return table


if __name__ == "__main__":
    with open("config.json") as f:
        config = json.load(f)
    today = datetime.date.today()
    if is_last_working_day(today.year, today.month):
        rows = generate_timesheet(today.year, today.month)
        table_text = format_table(rows)
        email_body = f"Hello Team,\n\nPlease find attached my timesheet for {today.strftime('%B %Y')}.\n\n{table_text}\nBest regards,\nVenkatesh\n816-204-0368"
        send_email(config["sender_email"], config["app_password"], config["recipient_email"], f"Monthly Timesheet – {today.strftime('%B %Y')}", email_body)


if True:  # Force send for testing
    rows = generate_timesheet(today.year, today.month)
    table_text = format_table(rows)
email_body = f"""Hello Team,

Please find attached my timesheet for {today.strftime('%B %Y')}.
"""
send_email(config["sender_email"], config["app_password"], config["recipient_email"], f"Monthly Timesheet – {today.strftime('%B %Y')}", email_body)
