# 📦 Project Structure

This document explains the new organized structure of the Monthly Timesheet Automation project.

## 🗂️ Directory Layout

```
MonthlyTimesheetAutomation/
│
├── 📄 README.md                    # Main project documentation
├── 📄 requirements.txt             # Python dependencies
├── 📄 .gitignore                   # Git ignore rules
│
├── 🚀 run_gui.py                   # Launcher: GUI application
├── 🚀 run_scheduler.py             # Launcher: Automated scheduler
│
├── 📂 src/                         # Source code
│   └── timesheet_automation/       # Main package
│       ├── __init__.py
│       ├── generate_timesheet.py   # Timesheet generation logic
│       ├── email_sender.py         # Email sending with HTML
│       ├── scheduler.py            # Original scheduler
│       ├── auto_scheduler.py       # Background automation
│       └── timesheet_gui.py        # GUI application
│
├── 📂 config/                      # Configuration files
│   ├── config.template.json        # Config template (safe to share)
│   ├── config.json                 # Your config (DO NOT COMMIT!)
│   └── public_holidays.json        # Holiday definitions
│
├── 📂 scripts/                     # Setup and utility scripts
│   ├── setup_automation.sh         # macOS automation setup
│   ├── run_scheduler.bat           # Windows launcher
│   ├── prepare_for_sharing.sh      # Mac preparation script
│   ├── prepare_for_sharing.bat     # Windows preparation script
│   └── com.timesheet.automation.plist  # macOS service config
│
├── 📂 docs/                        # Documentation
│   ├── QUICK_START.md             # 5-minute setup guide
│   ├── AUTOMATION_README.md        # Automation details
│   ├── CONTRIBUTING.md             # Contribution guidelines
│   ├── BRANCH_PROTECTION_SETUP.md  # Branch protection guide
│   ├── PACKAGE_SUMMARY.md          # Package overview
│   ├── SHARING_CHECKLIST.md        # Sharing preparation
│   ├── FILE_STRUCTURE.txt          # Old structure reference
│   └── README.txt                  # Original readme
│
├── 📂 tests/                       # Test files (for future use)
│   └── (test files go here)
│
└── 📂 .github/                     # GitHub configuration
    ├── workflows/
    │   └── pr-checks.yml           # CI/CD workflow
    └── CODEOWNERS                  # Code owners file
```

---

## 🎯 Key Changes

### Before (Flat Structure):
```
Timesheet_Automation_Package/
├── generate_timesheet.py
├── email_sender.py
├── scheduler.py
├── auto_scheduler.py
├── timesheet_gui.py
├── config.template.json
├── public_holidays.json
├── setup_automation.sh
├── README.md
├── QUICK_START.md
└── ... (many more files)
```

### After (Organized Structure):
```
MonthlyTimesheetAutomation/
├── src/timesheet_automation/     # All Python code
├── config/                        # All configuration
├── scripts/                       # All scripts
├── docs/                          # All documentation
└── tests/                         # All tests
```

---

## 📝 Usage Changes

### Running the GUI

**Old way:**
```bash
python3 timesheet_gui.py
```

**New way:**
```bash
python3 run_gui.py
```

---

### Running the Scheduler

**Old way:**
```bash
python3 auto_scheduler.py
```

**New way:**
```bash
python3 run_scheduler.py
```

---

### Configuration Files

**Old location:**
```
./config.json
./public_holidays.json
```

**New location:**
```
./config/config.json
./config/public_holidays.json
```

---

## 🔧 Benefits of New Structure

### 1. **Better Organization**
   - ✅ Code separated from configuration
   - ✅ Documentation in dedicated folder
   - ✅ Scripts organized separately
   - ✅ Clear separation of concerns

### 2. **Scalability**
   - ✅ Easy to add new modules
   - ✅ Clear package structure
   - ✅ Room for tests
   - ✅ Professional layout

### 3. **Maintainability**
   - ✅ Easier to find files
   - ✅ Logical grouping
   - ✅ Clear import paths
   - ✅ Better for collaboration

### 4. **Standard Python Package**
   - ✅ Follows Python conventions
   - ✅ Can be installed as package
   - ✅ Ready for PyPI (if needed)
   - ✅ Professional structure

---

## 🔍 File Locations Quick Reference

### Need to...

**Run the GUI?**
→ `python3 run_gui.py`

**Run automation?**
→ `python3 run_scheduler.py`

**Configure settings?**
→ Edit `config/config.json`

**Add holidays?**
→ Edit `config/public_holidays.json`

**Read documentation?**
→ Check `docs/` folder or main `README.md`

**Set up automation?**
→ Run `scripts/setup_automation.sh` (Mac) or check `scripts/` folder

**Modify code?**
→ Edit files in `src/timesheet_automation/`

**Prepare for sharing?**
→ Run `scripts/prepare_for_sharing.sh` (Mac/Linux) or `.bat` (Windows)

---

## 📦 Package Installation (Optional)

You can now install this as a package:

```bash
# Install in development mode
pip install -e .
```

Then use it anywhere:

```python
from src.timesheet_automation import generate_timesheet, send_email

# Use the functions
timesheet = generate_timesheet(2025, 11)
```

---

## 🚀 For Developers

### Adding New Modules

Place new Python files in `src/timesheet_automation/`:

```python
# src/timesheet_automation/new_module.py

def new_function():
    pass
```

Update `src/timesheet_automation/__init__.py`:

```python
from .new_module import new_function

__all__ = ['generate_timesheet', 'send_email', 'new_function']
```

### Adding Tests

Place test files in `tests/`:

```python
# tests/test_generate_timesheet.py

import unittest
from src.timesheet_automation import generate_timesheet

class TestGenerateTimesheet(unittest.TestCase):
    def test_basic_generation(self):
        result = generate_timesheet(2025, 11)
        self.assertIsNotNone(result)
```

---

## 📖 Documentation Structure

All documentation is now in the `docs/` folder:

- **QUICK_START.md** - Fast 5-minute setup
- **AUTOMATION_README.md** - Detailed automation guide
- **CONTRIBUTING.md** - How to contribute
- **BRANCH_PROTECTION_SETUP.md** - GitHub setup
- **PACKAGE_SUMMARY.md** - Complete overview
- **SHARING_CHECKLIST.md** - Before sharing with friends

Main **README.md** stays in root for GitHub visibility.

---

## ⚙️ Configuration Management

### Config Files

All configuration is in `config/`:

1. **config.template.json** - Template for new users
2. **config.json** - Your actual configuration (git-ignored)
3. **public_holidays.json** - Holiday definitions

### Creating Your Config

```bash
cd config
cp config.template.json config.json
# Edit config.json with your settings
```

---

## 🔒 Security

The new structure improves security:

- ✅ Config files separated in `config/` folder
- ✅ `.gitignore` updated for new structure
- ✅ Clear distinction between template and actual config
- ✅ Scripts folder for executable files only

---

## 🎓 Migration Guide

If you have the old structure:

1. **Pull latest changes:**
   ```bash
   git pull origin main
   ```

2. **Update your config:**
   ```bash
   mv config.json config/config.json  # If you have an old config
   ```

3. **Use new launchers:**
   ```bash
   python3 run_gui.py          # Instead of: python3 timesheet_gui.py
   python3 run_scheduler.py    # Instead of: python3 auto_scheduler.py
   ```

4. **Update any custom scripts** to use new paths

---

## 📞 Questions?

- Check main `README.md` for usage instructions
- Check `docs/QUICK_START.md` for quick setup
- Check `docs/CONTRIBUTING.md` for development guidelines
- Open an issue on GitHub for help

---

**The new structure makes the project more professional, organized, and easier to maintain!** 🎉
