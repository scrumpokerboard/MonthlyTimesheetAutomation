# 📦 Sharing Checklist

Before sharing this package with friends, follow these steps:

## 🔒 Security First

### Run the Preparation Script

**macOS/Linux:**
```bash
./prepare_for_sharing.sh
```

**Windows:**
```cmd
prepare_for_sharing.bat
```

This will:
- ✅ Remove your `config.json` (contains your email credentials)
- ✅ Remove log files
- ✅ Clean up Python cache
- ✅ Verify `config.template.json` is present

---

## 📋 Files to Include

### ✅ Required Files (Must Include):

**Core Python Scripts:**
- `generate_timesheet.py` - Timesheet generation logic
- `email_sender.py` - Email sending functionality
- `scheduler.py` - Original scheduler
- `timesheet_gui.py` - GUI button interface
- `auto_scheduler.py` - Automated background scheduler

**Configuration:**
- `config.template.json` - Template for users to create their config
- `public_holidays.json` - Holiday definitions
- `requirements.txt` - Python dependencies

**Documentation:**
- `README.md` - Complete setup guide
- `QUICK_START.md` - Fast setup instructions
- `AUTOMATION_README.md` - Detailed automation guide

**Setup Scripts:**
- `setup_automation.sh` - macOS automation setup
- `run_scheduler.bat` - Windows scheduler launcher
- `com.timesheet.automation.plist` - macOS service config

**Helper Scripts:**
- `.gitignore` - Git ignore rules

---

### ❌ Files to EXCLUDE:

**NEVER share these files:**
- ❌ `config.json` - Contains your email and password!
- ❌ `scheduler.log` - Contains your activity logs
- ❌ `scheduler_error.log` - May contain sensitive info
- ❌ `__pycache__/` - Python cache folder

---

## 📤 How to Share

### Option 1: ZIP File

1. Run the preparation script (see above)
2. Go to the parent directory
3. Create a ZIP:

**macOS/Linux:**
```bash
cd ..
zip -r Timesheet_Automation_Package.zip Timesheet_Automation_Package/ -x "*/config.json" "*/.DS_Store" "*/__pycache__/*" "*.log"
```

**Windows:**
- Right-click the folder
- Select "Send to" → "Compressed (zipped) folder"

4. Share the ZIP file via email, cloud storage, etc.

---

### Option 2: Git Repository

1. Run the preparation script
2. Initialize git (if not already):
```bash
git init
```

3. Add files:
```bash
git add .
```

4. Commit:
```bash
git commit -m "Initial commit - Timesheet Automation"
```

5. Push to GitHub/GitLab and share the link

**Note:** The `.gitignore` file will automatically exclude sensitive files.

---

### Option 3: Cloud Storage

1. Run the preparation script
2. Upload the entire folder to:
   - Google Drive
   - Dropbox
   - OneDrive
   - etc.
3. Share the folder link with your friends

---

## ✅ Final Verification

Before sharing, double-check:

- [ ] `config.json` is NOT present in the folder
- [ ] `config.template.json` IS present
- [ ] `README.md` is included
- [ ] `QUICK_START.md` is included
- [ ] All `.py` files are present
- [ ] No `.log` files are present
- [ ] `requirements.txt` is included

---

## 📧 Message to Send with the Package

Here's a template message you can send to your friends:

---

**Subject:** Monthly Timesheet Automation Tool

Hi!

I'm sharing a timesheet automation tool that automatically generates and sends monthly timesheets via email.

**Features:**
- 🤖 Fully automated - runs in the background
- 📊 Professional HTML email formatting
- 🖱️ Optional GUI for manual sending
- 🔄 Works on Mac and Windows

**Quick Start:**
1. Open the folder
2. Read `QUICK_START.md` for fast setup (5 minutes)
3. Or read `README.md` for complete instructions

**What you'll need:**
- Python 3.7+
- Gmail account with App Password
- 5 minutes to set up

The README has detailed step-by-step instructions for everything!

Let me know if you have any questions!

---

## 🎯 What Your Friends Need to Do

After receiving the package, they should:

1. **Extract** the folder (if zipped)
2. **Read** `QUICK_START.md` or `README.md`
3. **Install** Python dependencies: `pip install -r requirements.txt`
4. **Create** their own `config.json` from `config.template.json`
5. **Configure** with their Gmail credentials
6. **Choose** how to run (GUI, manual scheduler, or automated)

---

## ❓ Common Questions from Recipients

### "Where do I get the app password?"

Direct them to the Configuration section in README.md:
- Go to Google Account → Security
- Enable 2-Step Verification
- Generate App Password
- Copy into config.json

### "It's not working!"

Ask them to:
1. Check `scheduler_error.log` for errors
2. Verify their `config.json` is correct
3. Test with the GUI first: `python3 timesheet_gui.py`
4. Read the Troubleshooting section in README.md

### "Can I customize the email content?"

Yes! They can edit:
- Email body in `auto_scheduler.py` or `timesheet_gui.py`
- Working hours in `generate_timesheet.py`
- Send time in `auto_scheduler.py`

---

**Happy Sharing! 🚀**
