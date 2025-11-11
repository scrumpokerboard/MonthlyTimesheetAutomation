import tkinter as tk
from tkinter import messagebox
import datetime
import json
import os
import sys

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.timesheet_automation.generate_timesheet import generate_timesheet
from src.timesheet_automation.email_sender import send_email


def format_table(rows):
    table = """| Week No. | Date Range | Working Days | Public Holidays | Total Hours Worked | Remarks |
|-----------|------------|--------------|-----------------|-------------------|--------|
"""
    for r in rows:
        table += f"| {r['Week No.']} | {r['Date Range']} | {r['Working Days']} | {r['Public Holidays']} | {r['Total Hours Worked']} hrs | {r['Remarks']} |\n"
    return table


def send_timesheet():
    try:
        # Disable button while sending
        send_button.config(state="disabled", text="Sending...")
        root.update()

        # Load config from project root
        config_path = os.path.join(os.path.dirname(__file__), '../../config/config.json')
        with open(config_path) as f:
            config = json.load(f)

        # Generate timesheet
        today = datetime.date.today()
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

        # Show success message
        messagebox.showinfo(
            "Success",
            f"Timesheet for {today.strftime('%B %Y')} sent successfully!"
        )

    except Exception as e:
        messagebox.showerror("Error", f"Failed to send email:\n{str(e)}")

    finally:
        # Re-enable button
        send_button.config(state="normal", text="Send Timesheet Email")


# Create main window
root = tk.Tk()
root.title("Timesheet Automation")
root.geometry("400x250")
root.resizable(False, False)

# Configure styling
root.configure(bg="#f0f0f0")

# Title label
title_label = tk.Label(
    root,
    text="Monthly Timesheet Automation",
    font=("Arial", 16, "bold"),
    bg="#f0f0f0",
    fg="#333333"
)
title_label.pack(pady=20)

# Info label
today = datetime.date.today()
info_label = tk.Label(
    root,
    text=f"Current Month: {today.strftime('%B %Y')}",
    font=("Arial", 12),
    bg="#f0f0f0",
    fg="#666666"
)
info_label.pack(pady=10)

# Send button
send_button = tk.Button(
    root,
    text="Send Timesheet Email",
    command=send_timesheet,
    font=("Arial", 14, "bold"),
    bg="#007bff",
    fg="white",
    activebackground="#0056b3",
    activeforeground="white",
    cursor="hand2",
    width=20,
    height=2,
    relief="flat",
    borderwidth=0,
    highlightthickness=0,
    highlightbackground="#007bff",
    padx=10,
    pady=5
)
send_button.pack(pady=20)

# Footer label
footer_label = tk.Label(
    root,
    text="Click the button to generate and send your timesheet",
    font=("Arial", 9),
    bg="#f0f0f0",
    fg="#999999"
)
footer_label.pack(pady=10)

# Run the application
root.mainloop()
