import datetime
import json
import os
import sys

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.timesheet_automation.generate_timesheet import generate_timesheet
from src.timesheet_automation.email_sender import send_email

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
    config_path = os.path.join(os.path.dirname(__file__), '../../config/config.json')
    with open(config_path) as f:
        config = json.load(f)
    today = datetime.date.today()

    # Force send for testing - change to False for production
    if True or is_last_working_day(today.year, today.month):
        rows = generate_timesheet(today.year, today.month)
        table_text = format_table(rows)
        email_body = f"""Hello Team,

Please find attached my timesheet for {today.strftime('%B %Y')}.

{table_text}
Best regards,
Venkatesh
816-204-0368"""
        send_email(config["sender_email"], config["app_password"], config["recipient_email"], f"Monthly Timesheet – {today.strftime('%B %Y')}", email_body)
