Timesheet Automation Package

This package automatically generates a monthly timesheet and emails it to your employer on the last working day of each month at 6 PM EST.

Setup Instructions:
1. Install Python 3.x if not already installed.
2. Install required packages: pandas
   - pip install pandas
3. Update config.json with your Gmail credentials and employer email.
4. Schedule scheduler.py to run daily (Windows Task Scheduler or cron) at 6 PM local time.
5. The script will check if today is the last working day and send the timesheet email automatically.
