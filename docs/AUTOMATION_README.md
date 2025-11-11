# Timesheet Automation Setup Guide

## Overview
This automation will automatically send your monthly timesheet on the last working day of each month at 6:00 PM.

## Quick Setup (Recommended)

### Option 1: Automatic Background Service (macOS)

Run this single command to set up automatic scheduling:

```bash
./setup_automation.sh
```

This will:
- Install the automation as a background service
- Start running immediately
- Continue running even after system restarts
- Check every day at 6:00 PM if it's the last working day
- Automatically send the timesheet email

### Option 2: Manual Run (Keep Terminal Open)

If you prefer to run it manually when needed:

```bash
python3 auto_scheduler.py
```

**Note:** The terminal must stay open for this to work.

## How It Works

1. **Daily Check**: Every day at 6:00 PM, the scheduler wakes up
2. **Last Working Day Detection**: It checks if today is the last working day of the month
3. **Automatic Send**: If yes, it generates and sends the timesheet email automatically
4. **Logging**: All actions are logged for your reference

## Managing the Automation

### Check if automation is running:
```bash
launchctl list | grep com.timesheet.automation
```

### View logs:
```bash
# View main log
cat scheduler.log

# View error log (if any issues)
cat scheduler_error.log

# Watch logs in real-time
tail -f scheduler.log
```

### Stop the automation:
```bash
launchctl unload ~/Library/LaunchAgents/com.timesheet.automation.plist
```

### Restart the automation:
```bash
launchctl load ~/Library/LaunchAgents/com.timesheet.automation.plist
```

### Permanently remove the automation:
```bash
launchctl unload ~/Library/LaunchAgents/com.timesheet.automation.plist
rm ~/Library/LaunchAgents/com.timesheet.automation.plist
```

## Testing

To test if the automation is working without waiting for 6 PM:

1. Edit `auto_scheduler.py` and temporarily change the time:
   ```python
   # Change this line:
   schedule.every().day.at("18:00").do(send_monthly_timesheet)

   # To a time in the next few minutes, for example:
   schedule.every().day.at("14:25").do(send_monthly_timesheet)
   ```

2. Restart the service:
   ```bash
   launchctl unload ~/Library/LaunchAgents/com.timesheet.automation.plist
   launchctl load ~/Library/LaunchAgents/com.timesheet.automation.plist
   ```

3. Check the logs after the scheduled time passes

## GUI Button Option

If you prefer manual control with a button, use:
```bash
python3 timesheet_gui.py
```

## Troubleshooting

### Automation not sending emails?
1. Check logs: `cat scheduler_error.log`
2. Verify config.json has correct email credentials
3. Ensure python3 path is correct in the plist file

### How to change the time?
Edit line in `auto_scheduler.py`:
```python
schedule.every().day.at("18:00").do(send_monthly_timesheet)  # Change "18:00" to your preferred time
```

Then restart the service.

## Files Created

- `auto_scheduler.py` - Main automation script
- `com.timesheet.automation.plist` - macOS service configuration
- `setup_automation.sh` - Easy setup script
- `scheduler.log` - Activity log
- `scheduler_error.log` - Error log

## Support

For issues or questions, check the log files first. They contain detailed information about what the automation is doing.
