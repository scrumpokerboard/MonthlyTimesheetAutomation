# 🚀 Quick Start Guide

Get your timesheet automation running in **5 minutes**!

---

## ⚡ Fast Setup (3 Steps)

### Step 1: Install Python Dependencies

Open Terminal (macOS) or Command Prompt (Windows) in the project folder:

```bash
pip3 install -r requirements.txt
```

Or:

```bash
pip install -r requirements.txt
```

---

### Step 2: Configure Your Email

1. **Copy the template**:

   **macOS/Linux:**
   ```bash
   cp config.template.json config.json
   ```

   **Windows:**
   ```cmd
   copy config.template.json config.json
   ```

2. **Edit `config.json`** with your details:
   ```json
   {
       "sender_email": "your_email@gmail.com",
       "app_password": "your_gmail_app_password",
       "recipient_email": "recipient@example.com",
       "send_time": "18:00"
   }
   ```

3. **Get Gmail App Password**:
   - Go to: https://myaccount.google.com/security
   - Enable **2-Step Verification** (if not already enabled)
   - Go to **App passwords**
   - Generate password for **Mail** → **Other device**
   - Copy the 16-character password (remove spaces)
   - Paste into `config.json` as `app_password`

---

### Step 3: Choose How to Run

#### 🖱️ Option A: GUI Button (Manual Send)

```bash
python3 timesheet_gui.py
```

Click the button whenever you want to send your timesheet.

---

#### 🤖 Option B: Full Automation (Set & Forget)

**macOS:**
```bash
./setup_automation.sh
```

**Windows:**
1. Double-click `run_scheduler.bat`
2. Follow the README instructions for Task Scheduler setup

---

## ✅ Verify It's Working

### Test the GUI:
```bash
python3 timesheet_gui.py
```
Click the button - you should receive an email!

### Check Automation Status:

**macOS:**
```bash
launchctl list | grep com.timesheet.automation
cat scheduler.log
```

**Windows:**
Open Task Scheduler and check if "Timesheet Automation" task is running.

---

## 🎯 What Happens Next?

- ⏰ Every day at 6:00 PM, the system checks if it's the last working day
- 📅 On the last working day of the month, it automatically sends your timesheet
- 📧 You receive a professionally formatted email with your hours
- 📝 All activities are logged in `scheduler.log`

---

## ❓ Need Help?

Check the full **README.md** for:
- Detailed setup instructions
- Troubleshooting guide
- Customization options
- FAQ

---

**That's it! You're all set! 🎉**
