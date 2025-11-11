import schedule
import time
import datetime
import json
import calendar
import os
import sys

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.timesheet_automation.generate_timesheet import generate_timesheet
from src.timesheet_automation.email_sender import send_email


def is_last_working_day(year, month):
    """Check if today is the last working day of the month"""
    cal = calendar.Calendar()
    month_days = [d for d in cal.itermonthdates(year, month) if d.month == month]
    workdays = [d for d in month_days if d.weekday() < 5]
    return datetime.date.today() == workdays[-1]


def format_table(rows):
    """Format timesheet data as a markdown table"""
    table = """| Week No. | Date Range | Working Days | Public Holidays | Total Hours Worked | Remarks |
|-----------|------------|--------------|-----------------|-------------------|--------|
"""
    for r in rows:
        table += f"| {r['Week No.']} | {r['Date Range']} | {r['Working Days']} | {r['Public Holidays']} | {r['Total Hours Worked']} hrs | {r['Remarks']} |\n"
    return table


def send_monthly_timesheet():
    """Send timesheet if today is the last working day of the month"""
    try:
        today = datetime.date.today()

        # Check if today is the last working day
        if not is_last_working_day(today.year, today.month):
            print(f"[{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Not the last working day. Skipping.")
            return

        print(f"[{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Last working day detected! Generating and sending timesheet...")

        # Load config from project root
        config_path = os.path.join(os.path.dirname(__file__), '../../config/config.json')
        with open(config_path) as f:
            config = json.load(f)

        # Generate timesheet
        rows = generate_timesheet(today.year, today.month)
        table_text = format_table(rows)

        # Create email body
        email_body = f"""Hello Team,

Please find attached my timesheet for {today.strftime('%B %Y')}.

{table_text}
Best regards,
Venkatesh
816-204-0368"""

        # Send email
        send_email(
            config["sender_email"],
            config["app_password"],
            config["recipient_email"],
            f"Monthly Timesheet – {today.strftime('%B %Y')}",
            email_body
        )

        print(f"[{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Timesheet sent successfully!")

    except Exception as e:
        print(f"[{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ERROR: {str(e)}")


def run_scheduler():
    """Run the scheduler continuously"""
    # Schedule the job to run every day at 6:00 PM
    schedule.every().day.at("18:00").do(send_monthly_timesheet)

    print("=" * 60)
    print("Timesheet Automation Scheduler Started")
    print("=" * 60)
    print(f"Start Time: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("Schedule: Every day at 6:00 PM")
    print("Action: Check if last working day and send timesheet")
    print("=" * 60)
    print("\nScheduler is running... Press Ctrl+C to stop.\n")

    # Keep the scheduler running
    while True:
        schedule.run_pending()
        time.sleep(60)  # Check every minute


if __name__ == "__main__":
    run_scheduler()
