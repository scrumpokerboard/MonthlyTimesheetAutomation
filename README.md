# 📅 Monthly Timesheet Automation

Automatically generate and send monthly timesheets via email on the last working day of each month at 6:00 PM.

> **📦 New Organized Structure!** The project now has a professional package structure with organized folders for source code, configuration, scripts, and documentation. See [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) for details.

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Create your config
cp config/config.template.json config/config.json
# Edit config/config.json with your Gmail credentials

# 3. Run the GUI
python3 run_gui.py

# OR run automated scheduler
python3 run_scheduler.py
```

## ✨ Features

- 🤖 **Fully Automated**: Runs in the background and sends timesheets automatically
- 📊 **Professional HTML Tables**: Beautifully formatted timesheet tables in emails
- 🖱️ **GUI Option**: Manual send with a simple button click
- 🔄 **Cross-Platform**: Works on both macOS and Windows
- 📝 **Detailed Logs**: Track all automation activities
- ⚙️ **Configurable**: Easy to customize schedule and settings

---

## 📋 Table of Contents

1. [Prerequisites](#-prerequisites)
2. [Installation](#-installation)
3. [Configuration](#-configuration)
4. [Usage Options](#-usage-options)
5. [Automation Setup](#-automation-setup)
6. [Customization](#-customization)
7. [Troubleshooting](#-troubleshooting)

---

## 🔧 Prerequisites

### For All Users

- **Python 3.7+** installed on your system
- **Gmail account** with App Password enabled
- **Internet connection**

### Check Python Installation

```bash
python3 --version
```

If Python is not installed:
- **Windows**: Download from [python.org](https://www.python.org/downloads/)
- **macOS**: Install via Homebrew: `brew install python3` or download from [python.org](https://www.python.org/downloads/)

---

## 📥 Installation

### Step 1: Download the Project

Download and extract the `Timesheet_Automation_Package` folder to your preferred location.

### Step 2: Install Required Libraries

Open Terminal (macOS) or Command Prompt (Windows) and navigate to the project folder:

```bash
cd path/to/Timesheet_Automation_Package
```

Install dependencies:

```bash
pip3 install schedule
```

Or if using `pip`:

```bash
pip install schedule
```

**Note**: The `tkinter` library (for GUI) comes pre-installed with Python.

---

## ⚙️ Configuration

### Step 1: Create Your Configuration File

1. Copy `config.template.json` to `config.json`:

**macOS/Linux:**
```bash
cp config.template.json config.json
```

**Windows:**
```cmd
copy config.template.json config.json
```

2. Edit `config.json` with your details:

```json
{
    "sender_email": "your_email@gmail.com",
    "app_password": "your_16_character_app_password",
    "recipient_email": "recipient_email@example.com",
    "send_time": "18:00"
}
```

### Step 2: Generate Gmail App Password

**IMPORTANT**: Do NOT use your regular Gmail password. You must create an App Password.

1. Go to your Google Account: [myaccount.google.com](https://myaccount.google.com)
2. Navigate to **Security** → **2-Step Verification** (enable if not already enabled)
3. Scroll down to **App passwords**
4. Select app: **Mail**
5. Select device: **Other** (name it "Timesheet Automation")
6. Click **Generate**
7. Copy the 16-character password (e.g., `abcd efgh ijkl mnop`)
8. Paste it into `config.json` as `app_password` (remove spaces: `abcdefghijklmnop`)

### Step 3: Configure Public Holidays (Optional)

Edit `public_holidays.json` to add holidays for your region:

```json
{
    "2025": ["2025-01-01", "2025-07-04", "2025-12-25"]
}
```

---

## 🚀 Usage Options

You have **3 ways** to use this application:

### Option 1: GUI Button (Manual Send)

Perfect for manual control with a visual interface.

```bash
python3 timesheet_gui.py
```

**Features:**
- ✅ Simple button interface
- ✅ Shows current month
- ✅ Visual success/error notifications
- ✅ No scheduling - send on demand

---

### Option 2: Manual Scheduler (Keep Terminal Open)

Runs continuously and checks every day at 6:00 PM.

```bash
python3 auto_scheduler.py
```

**Features:**
- ✅ Automatic daily checks
- ✅ Sends on last working day only
- ✅ Real-time console logs

**Note:** Terminal window must remain open.

---

### Option 3: Background Automation (Fully Automatic)

Set it up once and forget it - runs even after system restarts.

#### 🍎 macOS Setup

Run the setup script:

```bash
chmod +x setup_automation.sh
./setup_automation.sh
```

**What it does:**
- Installs as a system service
- Runs automatically on startup
- Continues running in background
- No terminal window needed

**Manage the service:**

```bash
# Check if running
launchctl list | grep com.timesheet.automation

# Stop the service
launchctl unload ~/Library/LaunchAgents/com.timesheet.automation.plist

# Start the service
launchctl load ~/Library/LaunchAgents/com.timesheet.automation.plist

# View logs
cat scheduler.log
tail -f scheduler.log  # Real-time monitoring
```

#### 🪟 Windows Setup

##### Option A: Task Scheduler (Recommended)

1. **Create a batch file** (`run_scheduler.bat`):

```batch
@echo off
cd /d "C:\path\to\Timesheet_Automation_Package"
python auto_scheduler.py
```

2. **Open Task Scheduler**:
   - Press `Win + R`, type `taskschd.msc`, press Enter

3. **Create New Task**:
   - Click **"Create Task"** (not "Create Basic Task")
   - **General Tab**:
     - Name: `Timesheet Automation`
     - Description: `Sends monthly timesheets automatically`
     - Check: **"Run whether user is logged on or not"**
     - Check: **"Run with highest privileges"**

   - **Triggers Tab**:
     - Click **"New"**
     - Begin the task: **"At startup"**
     - Click **OK**

   - **Actions Tab**:
     - Click **"New"**
     - Action: **"Start a program"**
     - Program/script: `C:\path\to\Timesheet_Automation_Package\run_scheduler.bat`
     - Click **OK**

   - **Settings Tab**:
     - Check: **"Allow task to be run on demand"**
     - Check: **"Run task as soon as possible after a scheduled start is missed"**
     - Check: **"If the task fails, restart every: 1 minute"**
     - Attempt to restart up to: **3 times**

4. **Click OK** and enter your Windows password if prompted

##### Option B: Startup Folder (Simple)

1. Create `run_scheduler.bat` (see above)
2. Press `Win + R`, type `shell:startup`, press Enter
3. Create a shortcut to `run_scheduler.bat` in this folder
4. The script will run on every Windows startup

**Manage Windows automation:**

```cmd
# Stop: Close the command prompt window or use Task Manager
# Start: Run the batch file or restart your computer
# View logs: Open scheduler.log in the project folder
```

---

## 🎨 Customization

### Change Send Time

Edit `auto_scheduler.py`, line ~55:

```python
# Change from 6 PM to your preferred time
schedule.every().day.at("18:00").do(send_monthly_timesheet)
# Example: 5:30 PM → "17:30"
# Example: 9 AM → "09:00"
```

**For macOS background service**: Restart after changes:
```bash
launchctl unload ~/Library/LaunchAgents/com.timesheet.automation.plist
launchctl load ~/Library/LaunchAgents/com.timesheet.automation.plist
```

### Customize Email Content

Edit the email body in `auto_scheduler.py` or `timesheet_gui.py`:

```python
email_body = f"""Hello Team,

Please find attached my timesheet for {today.strftime('%B %Y')}.

{table_text}
Best regards,
Your Name
Your Phone Number"""
```

### Modify Working Hours

Edit `generate_timesheet.py` to change default working hours per day.

---

## 📁 Project Structure

```
Timesheet_Automation_Package/
│
├── README.md                      # This file
├── AUTOMATION_README.md           # Detailed automation guide
├── config.template.json           # Template configuration
├── config.json                    # Your configuration (create this)
├── public_holidays.json           # Holiday definitions
│
├── generate_timesheet.py          # Timesheet generation logic
├── email_sender.py                # Email sending with HTML formatting
├── scheduler.py                   # Original scheduler script
│
├── timesheet_gui.py               # GUI application (Option 1)
├── auto_scheduler.py              # Automated scheduler (Options 2 & 3)
│
├── setup_automation.sh            # macOS automation setup
├── com.timesheet.automation.plist # macOS service configuration
│
├── scheduler.log                  # Activity logs (created on run)
└── scheduler_error.log            # Error logs (created on run)
```

---

## 🐛 Troubleshooting

### Email Not Sending

**Problem**: Email fails to send

**Solutions**:
1. ✅ Verify Gmail App Password is correct in `config.json`
2. ✅ Ensure 2-Step Verification is enabled on your Google Account
3. ✅ Check that you're using App Password, not regular password
4. ✅ Verify internet connection
5. ✅ Check `scheduler_error.log` for details

### Gmail App Password Not Working

**Problem**: Authentication fails even with App Password

**Solutions**:
1. ✅ Remove all spaces from the App Password in `config.json`
2. ✅ Generate a new App Password and try again
3. ✅ Ensure "Less secure app access" is not blocking (though App Passwords should bypass this)

### Automation Not Running (macOS)

**Problem**: Service not starting automatically

**Solutions**:
```bash
# Check if service is loaded
launchctl list | grep com.timesheet.automation

# Check for errors
cat scheduler_error.log

# Verify Python path in plist file
cat com.timesheet.automation.plist

# Manually load the service
launchctl load ~/Library/LaunchAgents/com.timesheet.automation.plist
```

### Automation Not Running (Windows)

**Problem**: Task Scheduler task not executing

**Solutions**:
1. ✅ Check Task Scheduler → Task Status shows "Running"
2. ✅ Verify the batch file path is correct
3. ✅ Run the batch file manually to test
4. ✅ Check "Last Run Result" in Task Scheduler (should be 0x0 for success)
5. ✅ Ensure Python is in system PATH

### Python Not Found

**Problem**: `python3: command not found` or similar

**Solutions**:
- **macOS**: Use `python` instead of `python3`, or install Python 3
- **Windows**: Use `python` instead of `python3`, or add Python to PATH during installation
- Reinstall Python with "Add to PATH" option checked

### GUI Window Not Appearing

**Problem**: Running `timesheet_gui.py` but no window shows

**Solutions**:
1. ✅ Ensure `tkinter` is installed (comes with Python)
2. ✅ Try running with: `python3 -m tkinter` to test tkinter
3. ✅ On macOS: Install Python from python.org (not Homebrew) for better tkinter support
4. ✅ Check for error messages in terminal

### Wrong Last Working Day Detection

**Problem**: Email sent on wrong day

**Solutions**:
1. ✅ Verify `public_holidays.json` has correct holidays for your region
2. ✅ Check the `is_last_working_day()` function logic in `auto_scheduler.py`
3. ✅ Test manually: `python3 -c "from auto_scheduler import is_last_working_day; import datetime; d = datetime.date.today(); print(is_last_working_day(d.year, d.month))"`

---

## 🧪 Testing the Automation

### Test Without Waiting

1. **Edit `auto_scheduler.py`** line ~55:

```python
# Original:
schedule.every().day.at("18:00").do(send_monthly_timesheet)

# Change to current time + 2 minutes (example: if now is 2:30 PM, use "14:32"):
schedule.every().day.at("14:32").do(send_monthly_timesheet)
```

2. **Temporarily modify the check** (line ~25):

```python
# Original:
if not is_last_working_day(today.year, today.month):
    print(f"[{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Not the last working day. Skipping.")
    return

# Change to (for testing):
if False:  # Temporarily disabled for testing
    print(f"[{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Not the last working day. Skipping.")
    return
```

3. **Run and watch**:

```bash
python3 auto_scheduler.py
```

4. **Restore original code** after testing!

---

## 📊 How It Works

1. **Daily Check**: At 6:00 PM every day, the scheduler wakes up
2. **Last Working Day Detection**:
   - Calculates all working days (Mon-Fri) in the current month
   - Excludes public holidays from `public_holidays.json`
   - Checks if today matches the last working day
3. **Timesheet Generation**:
   - Generates weekly breakdown of working days
   - Calculates total hours (8 hours × working days)
   - Formats data into a professional table
4. **Email Sending**:
   - Converts markdown table to HTML for proper formatting
   - Sends multipart email (plain text + HTML)
   - Logs success/failure

---

## 🤝 Sharing with Friends

### Before Sharing:

1. **Remove your personal config**:
   ```bash
   rm config.json
   ```

2. **Keep the template**:
   - Ensure `config.template.json` is included

3. **Share the entire folder** with these files:
   - All `.py` files
   - `config.template.json`
   - `public_holidays.json`
   - `README.md`
   - `setup_automation.sh` (for macOS users)
   - `com.timesheet.automation.plist` (for macOS users)

### For Recipients:

1. Follow the [Installation](#-installation) section
2. Follow the [Configuration](#-configuration) section
3. Choose your preferred [Usage Option](#-usage-options)

---

## 📞 Support

For issues:
1. Check the logs: `cat scheduler.log` or `cat scheduler_error.log`
2. Review [Troubleshooting](#-troubleshooting) section
3. Ensure all configuration steps were followed correctly

---

## 📄 License

Free to use and modify for personal and commercial purposes.

---

## 🎉 Credits

Created with ❤️ for automated timesheet management.

---

**Enjoy automated timesheet sending! 🚀**
