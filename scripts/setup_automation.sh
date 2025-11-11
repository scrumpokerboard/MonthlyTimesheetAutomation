#!/bin/bash

echo "========================================"
echo "Timesheet Automation Setup"
echo "========================================"
echo ""

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PLIST_FILE="$SCRIPT_DIR/com.timesheet.automation.plist"
LAUNCH_AGENTS_DIR="$HOME/Library/LaunchAgents"
DEST_PLIST="$LAUNCH_AGENTS_DIR/com.timesheet.automation.plist"

# Create LaunchAgents directory if it doesn't exist
if [ ! -d "$LAUNCH_AGENTS_DIR" ]; then
    echo "Creating LaunchAgents directory..."
    mkdir -p "$LAUNCH_AGENTS_DIR"
fi

# Copy plist file to LaunchAgents
echo "Installing automation service..."
cp "$PLIST_FILE" "$DEST_PLIST"

# Load the service
echo "Starting automation service..."
launchctl unload "$DEST_PLIST" 2>/dev/null  # Unload if already exists
launchctl load "$DEST_PLIST"

echo ""
echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "The timesheet automation is now running in the background."
echo "It will automatically:"
echo "  - Check every day at 6:00 PM"
echo "  - Send timesheet on the last working day of each month"
echo ""
echo "Logs are saved to:"
echo "  - $SCRIPT_DIR/scheduler.log"
echo "  - $SCRIPT_DIR/scheduler_error.log"
echo ""
echo "To stop the automation:"
echo "  launchctl unload ~/Library/LaunchAgents/com.timesheet.automation.plist"
echo ""
echo "To restart the automation:"
echo "  launchctl load ~/Library/LaunchAgents/com.timesheet.automation.plist"
echo ""
echo "To check status:"
echo "  launchctl list | grep com.timesheet.automation"
echo ""
