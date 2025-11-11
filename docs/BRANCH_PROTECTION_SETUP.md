# 🔒 Branch Protection Setup Guide

This guide will help you configure branch protection rules for the `main` branch to require code approvals before merging.

---

## 📋 Quick Setup Steps

### Step 1: Go to Repository Settings

1. Go to: https://github.com/scrumpokerboard/MonthlyTimesheetAutomation
2. Click on **Settings** tab
3. In the left sidebar, click **Branches** (under "Code and automation")

---

### Step 2: Add Branch Protection Rule

1. Click **Add rule** or **Add branch protection rule**
2. In "Branch name pattern", enter: `main`

---

### Step 3: Configure Protection Rules

Enable the following settings:

#### ✅ **Require a pull request before merging**
- Check this box
- **Require approvals**: Set to `1` (or more if desired)
- ✅ Check: **Dismiss stale pull request approvals when new commits are pushed**
- ✅ Check: **Require review from Code Owners** (optional)

#### ✅ **Require status checks to pass before merging**
- Check this box
- ✅ Check: **Require branches to be up to date before merging**
- Search and add these status checks (after your first PR):
  - `Code Quality Checks`
  - `Run Tests`
  - `Documentation Check`

#### ✅ **Require conversation resolution before merging**
- Check this box (ensures all PR comments are resolved)

#### ✅ **Require signed commits** (optional but recommended)
- Check this box for extra security

#### ✅ **Require linear history** (optional)
- Check this box to prevent merge commits

#### ✅ **Do not allow bypassing the above settings**
- Check this box
- This ensures even admins must follow the rules

#### ⚠️ **Include administrators**
- Check this box (applies rules to admins too)

---

### Step 4: Save Changes

1. Scroll down
2. Click **Create** or **Save changes**

---

## 🎯 What This Achieves

With these settings:

✅ **No direct commits to main** - All changes must go through pull requests
✅ **Required code reviews** - At least 1 approval needed before merging
✅ **Automated checks** - CI/CD must pass before merging
✅ **Fresh reviews** - New commits invalidate old approvals
✅ **Discussion required** - All comments must be resolved
✅ **Applies to everyone** - Even repository admins must follow rules

---

## 📝 Workflow After Setup

### For Contributors:

1. **Create a feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make changes and commit**:
   ```bash
   git add .
   git commit -m "Your commit message"
   ```

3. **Push to GitHub**:
   ```bash
   git push origin feature/your-feature-name
   ```

4. **Create Pull Request**:
   - Go to GitHub repository
   - Click "Pull requests" → "New pull request"
   - Select your branch
   - Fill in PR description
   - Click "Create pull request"

5. **Wait for approval**:
   - Automated checks will run
   - Request review from team members
   - Address any feedback
   - Get approval(s)

6. **Merge**:
   - Once approved and checks pass
   - Click "Merge pull request"

---

## 🔍 Visual Guide

### Navigate to Settings → Branches

```
Repository → Settings → Branches → Add rule
```

### Configure These Settings

```
Branch name pattern: main

☑ Require a pull request before merging
  ☑ Require approvals: 1
  ☑ Dismiss stale pull request approvals when new commits are pushed

☑ Require status checks to pass before merging
  ☑ Require branches to be up to date before merging
  Status checks:
    - Code Quality Checks
    - Run Tests
    - Documentation Check

☑ Require conversation resolution before merging

☑ Require signed commits (optional)

☑ Do not allow bypassing the above settings

☑ Include administrators
```

---

## 🛠️ Additional Configuration (Optional)

### Add Code Owners (CODEOWNERS file)

Create `.github/CODEOWNERS`:

```
# Default owner for everything
*       @scrumpokerboard

# Python files require review
*.py    @scrumpokerboard

# Configuration files need extra attention
*.json  @scrumpokerboard

# Documentation
*.md    @scrumpokerboard
```

This automatically requests reviews from specified users.

---

### Enable Required Reviewers

In branch protection settings:
- Add specific reviewers who must approve
- Useful for critical files

---

### Set Up Auto-Merge (Optional)

1. Go to Settings → General
2. Scroll to "Pull Requests"
3. Enable: **Allow auto-merge**

Now PRs can be set to auto-merge once approved:
```bash
# Enable auto-merge on a PR
gh pr merge --auto --squash PR_NUMBER
```

---

## 🔐 Security Best Practices

### 1. Required Approvals
- **1 reviewer**: Good for small teams
- **2 reviewers**: Better for production code
- **3+ reviewers**: Critical infrastructure

### 2. Status Checks
The GitHub Actions workflow (`.github/workflows/pr-checks.yml`) provides:
- ✅ Code quality checks
- ✅ Security validation (no config.json)
- ✅ Python syntax validation
- ✅ Import verification
- ✅ Documentation validation

### 3. Protected Secrets
Ensure these are never committed:
- `config.json` (your credentials)
- `*.log` files
- `.env` files

The workflow automatically checks for `config.json`.

---

## 📊 Branch Protection Status

After setup, you'll see:

```
✅ Branch protection rule created
   • Requires 1 approval
   • Requires status checks
   • Requires conversations resolved
   • Applies to administrators
```

---

## 🚨 Troubleshooting

### Can't push to main directly?
**This is correct!** You must use pull requests now.

**Solution**: Create a feature branch:
```bash
git checkout -b feature/my-changes
git push origin feature/my-changes
```

### Status checks not appearing?
**Wait for first PR**: Status checks appear after the first PR runs them.

**Solution**: Create a test PR to trigger the workflow.

### Need emergency access?
**Temporarily disable protection**:
1. Settings → Branches
2. Edit rule
3. Uncheck settings
4. Make emergency change
5. Re-enable protection

---

## 📞 Quick Reference Commands

### Working with Protected Branch

```bash
# 1. Always work in feature branches
git checkout -b feature/new-feature

# 2. Make changes
git add .
git commit -m "Add new feature"

# 3. Push feature branch
git push origin feature/new-feature

# 4. Create PR on GitHub
# (Use GitHub UI or gh CLI)

# 5. After PR is approved and merged
git checkout main
git pull origin main

# 6. Delete old feature branch
git branch -d feature/new-feature
git push origin --delete feature/new-feature
```

---

## ✅ Verification

After setup, verify by trying to push to main:

```bash
git checkout main
echo "test" >> test.txt
git add test.txt
git commit -m "Test direct push"
git push origin main
```

**Expected result**: ❌ Push rejected with error message

This confirms branch protection is working! 🎉

---

## 📚 Additional Resources

- [GitHub Branch Protection Docs](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
- [Pull Request Reviews](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews)
- [GitHub Actions](https://docs.github.com/en/actions)

---

**Once configured, your main branch is protected! 🔒**
