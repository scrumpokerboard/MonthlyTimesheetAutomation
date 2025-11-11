# Contributing to Monthly Timesheet Automation

Thank you for your interest in contributing! This document provides guidelines for contributing to this project.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.7 or higher
- Git
- GitHub account
- Gmail account (for testing)

### Setup Development Environment

1. **Fork the repository** on GitHub

2. **Clone your fork**:
   ```bash
   git clone git@github.com:YOUR_USERNAME/MonthlyTimesheetAutomation.git
   cd MonthlyTimesheetAutomation
   ```

3. **Add upstream remote**:
   ```bash
   git remote add upstream git@github.com:scrumpokerboard/MonthlyTimesheetAutomation.git
   ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Create your config** (for testing):
   ```bash
   cp config.template.json config.json
   # Edit config.json with your test credentials
   ```

---

## 📋 Contribution Workflow

### 1. Create a Feature Branch

Always create a new branch for your changes:

```bash
git checkout -b feature/your-feature-name
```

Branch naming conventions:
- `feature/` - New features
- `bugfix/` - Bug fixes
- `docs/` - Documentation updates
- `refactor/` - Code refactoring
- `test/` - Test additions or modifications

Examples:
```bash
git checkout -b feature/add-pdf-export
git checkout -b bugfix/fix-email-encoding
git checkout -b docs/update-readme
```

---

### 2. Make Your Changes

- Write clean, readable code
- Follow Python PEP 8 style guidelines
- Add comments for complex logic
- Update documentation if needed

---

### 3. Test Your Changes

Before committing, test your changes:

**Test GUI:**
```bash
python3 timesheet_gui.py
```

**Test Automation:**
```bash
python3 auto_scheduler.py
# Press Ctrl+C after verifying it starts
```

**Test Imports:**
```bash
python3 -c "import generate_timesheet; import email_sender; import auto_scheduler"
```

---

### 4. Commit Your Changes

Write clear, descriptive commit messages:

```bash
git add .
git commit -m "Add feature: PDF export functionality

- Implemented PDF generation using reportlab
- Added export button to GUI
- Updated documentation with PDF instructions"
```

**Commit message format:**
- First line: Brief summary (50 chars or less)
- Blank line
- Detailed description (if needed)
- List specific changes with bullet points

---

### 5. Push to Your Fork

```bash
git push origin feature/your-feature-name
```

---

### 6. Create a Pull Request

1. Go to the [repository on GitHub](https://github.com/scrumpokerboard/MonthlyTimesheetAutomation)
2. Click **"Pull requests"** → **"New pull request"**
3. Click **"compare across forks"**
4. Select your fork and branch
5. Fill in the PR template (see below)
6. Click **"Create pull request"**

---

## 📝 Pull Request Guidelines

### PR Template

Use this template for your pull requests:

```markdown
## Description
Brief description of the changes made.

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Code refactoring
- [ ] Other (please describe)

## Changes Made
- Change 1
- Change 2
- Change 3

## Testing Done
Describe how you tested these changes:
- [ ] Tested GUI manually
- [ ] Tested automation scheduler
- [ ] Verified email sending works
- [ ] Checked cross-platform compatibility

## Screenshots (if applicable)
Add screenshots here

## Checklist
- [ ] My code follows the project's style guidelines
- [ ] I have commented my code where necessary
- [ ] I have updated the documentation
- [ ] My changes generate no new warnings
- [ ] I have tested my changes
- [ ] All automated checks pass
```

### PR Best Practices

✅ **Do:**
- Keep PRs focused on a single feature/fix
- Write clear descriptions
- Include screenshots for UI changes
- Update documentation
- Respond to review feedback promptly
- Resolve all conversations before requesting re-review

❌ **Don't:**
- Commit `config.json` with real credentials
- Include unrelated changes
- Push directly to main
- Ignore automated check failures
- Mix multiple features in one PR

---

## 🔍 Code Review Process

### What to Expect

1. **Automated Checks**: GitHub Actions will run automatically
   - Code quality checks
   - Security validation
   - Python syntax validation
   - Documentation checks

2. **Manual Review**: A maintainer will review your code
   - Code quality and style
   - Logic correctness
   - Documentation completeness
   - Test coverage

3. **Feedback**: You may receive comments requesting changes
   - Address each comment
   - Push new commits to the same branch
   - Request re-review when ready

4. **Approval**: Once approved and checks pass, your PR will be merged

### Review Checklist

Reviewers will check:
- ✅ Code quality and readability
- ✅ No security issues (credentials, etc.)
- ✅ Functionality works as described
- ✅ Documentation is updated
- ✅ No breaking changes to existing features
- ✅ Follows project conventions

---

## 📏 Coding Standards

### Python Style Guide

Follow [PEP 8](https://pep8.org/):

```python
# Good
def send_email(sender, recipient, subject, body):
    """Send an email with the given parameters.

    Args:
        sender: Email address of sender
        recipient: Email address of recipient
        subject: Email subject line
        body: Email body content
    """
    pass

# Bad
def sendEmail(s,r,sub,b):
    pass
```

### File Organization

- Keep related functions together
- Use meaningful variable names
- Add docstrings to functions
- Keep functions focused and small

### Comments

```python
# Good: Explain WHY, not WHAT
# Calculate business days excluding weekends and holidays
workdays = [d for d in month_days if d.weekday() < 5]

# Bad: Obvious comment
# Loop through days
for day in days:
    pass
```

---

## 🔒 Security Guidelines

### Never Commit Sensitive Data

❌ **Never commit:**
- `config.json` with real credentials
- API keys or passwords
- Personal email addresses
- Log files with sensitive info

✅ **Always:**
- Use `config.template.json` as example
- Add sensitive files to `.gitignore`
- Use environment variables for secrets
- Review changes before committing

### Check Before Committing

```bash
# Check what you're about to commit
git diff

# Ensure config.json is not staged
git status | grep config.json

# If config.json appears, unstage it
git reset config.json
```

---

## 🐛 Reporting Bugs

### Before Reporting

1. Check if the issue already exists
2. Try the latest version
3. Test with a clean config

### Bug Report Template

```markdown
**Describe the bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce:
1. Go to '...'
2. Click on '...'
3. See error

**Expected behavior**
What you expected to happen.

**Screenshots**
If applicable, add screenshots.

**Environment:**
- OS: [e.g., macOS 12.0, Windows 11]
- Python version: [e.g., 3.9.7]
- Package version: [e.g., commit hash]

**Additional context**
Any other relevant information.
```

---

## 💡 Suggesting Features

### Feature Request Template

```markdown
**Is your feature request related to a problem?**
A clear description of the problem.

**Describe the solution you'd like**
What you want to happen.

**Describe alternatives you've considered**
Other solutions you've thought about.

**Additional context**
Mockups, examples, or references.
```

---

## 🧪 Testing Guidelines

### Manual Testing

Before submitting a PR, test:

1. **GUI Application**:
   ```bash
   python3 timesheet_gui.py
   ```
   - Click the send button
   - Verify email is received
   - Check table formatting

2. **Automation Scheduler**:
   ```bash
   python3 auto_scheduler.py
   ```
   - Verify it starts without errors
   - Check log output
   - Test date detection logic

3. **Cross-Platform** (if possible):
   - Test on macOS
   - Test on Windows
   - Test on Linux

---

## 📚 Documentation

### Update Documentation When:

- Adding new features
- Changing configuration options
- Modifying setup process
- Fixing bugs that affect user behavior

### Documentation Files

- `README.md` - Main setup guide
- `QUICK_START.md` - Quick setup instructions
- `AUTOMATION_README.md` - Automation details
- Code comments and docstrings

---

## 🎯 Types of Contributions

We welcome all types of contributions:

### Code Contributions
- New features
- Bug fixes
- Performance improvements
- Code refactoring

### Documentation
- Improving README
- Adding examples
- Fixing typos
- Translating documentation

### Testing
- Writing tests
- Testing on different platforms
- Reporting bugs

### Design
- UI/UX improvements
- Icons and graphics
- Email templates

---

## 📞 Getting Help

### Questions?

- **GitHub Issues**: For bugs and feature requests
- **GitHub Discussions**: For questions and ideas
- **Documentation**: Check README.md first

### Contact

- Repository: https://github.com/scrumpokerboard/MonthlyTimesheetAutomation
- Issues: https://github.com/scrumpokerboard/MonthlyTimesheetAutomation/issues

---

## 📜 Code of Conduct

### Our Standards

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Assume good intentions

### Unacceptable Behavior

- Harassment or discrimination
- Trolling or insulting comments
- Personal attacks
- Publishing private information

---

## 🏆 Recognition

Contributors will be:
- Listed in the repository contributors
- Mentioned in release notes
- Credited in relevant documentation

---

## 📄 License

By contributing, you agree that your contributions will be licensed under the same license as the project.

---

**Thank you for contributing! 🎉**

Your contributions make this project better for everyone.
