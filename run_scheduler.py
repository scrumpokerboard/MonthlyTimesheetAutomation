#!/usr/bin/env python3
"""Launcher script for the Automated Scheduler"""

if __name__ == "__main__":
    from src.timesheet_automation import auto_scheduler
    auto_scheduler.run_scheduler()
