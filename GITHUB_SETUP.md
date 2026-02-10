# GitHub Setup Guide

## Creating Your GitHub Repository

### 1. Create GitHub Account
- Visit https://github.com
- Sign up if you don't have an account
- Verify your email

### 2. Create New Repository

**Method A: Via GitHub Web**
1. Go to https://github.com/new
2. Repository name: `bfhl-api`
3. Description: "BFHL REST API - Chitkara University Qualifier 1"
4. Select **Public** (Important for evaluation!)
5. DO NOT initialize with README (we have our own)
6. Click "Create repository"

**Method B: Via GitHub CLI**
```bash
gh repo create bfhl-api --public --source=. --remote=origin --push
```

### 3. Initialize Git in Your Project

```bash
cd C:\Users\jyoti\OneDrive\Desktop\Bajaj

# Initialize git
git init

# Configure git (first time only)
git config --global user.name "Your Name"
git config --global user.email "your_email@gmail.com"

# Add all files
git add .

# Make initial commit
git commit -m "Initial commit - BFHL API implementation"
```

### 4. Add Remote and Push

```bash
# Replace USERNAME with your GitHub username
git remote add origin https://github.com/USERNAME/bfhl-api.git

# Rename branch to main if needed
git branch -M main

# Push to GitHub
git push -u origin main
```

### 5. Verify on GitHub

1. Visit https://github.com/USERNAME/bfhl-api
2. Confirm all files are visible:
   - ✓ bajaj.py
   - ✓ requirements.txt
   - ✓ README.md
   - ✓ .env.example
   - ✓ .gitignore
   - ✓ Procfile
   - ✓ runtime.txt
   - ✓ test files

### 6. Make Repository Public (If Not Already)

1. Go to repository Settings
2. Scroll to "Danger Zone"
3. Ensure repository is Public

---

## GitHub Best Practices

### Writing Good Commit Messages
```bash
git commit -m "Add fibonacci operation to /bfhl endpoint"
git commit -m "Fix HCF calculation for multiple numbers"
git commit -m "Add error handling for invalid input"
```

### Updating Code Later
```bash
# Make changes to bajaj.py
# Stage changes
git add bajaj.py

# Commit with message
git commit -m "Update: Add more detailed error messages"

# Push to GitHub
git push origin main
```

### Viewing History
```bash
# See all commits
git log

# See recent changes
git log --oneline -5

# See file-specific history
git log -- bajaj.py
```

---

## Sharing Your Repository

**Your submission should include:**

1. **GitHub Repository URL**
   ```
   https://github.com/YOUR_USERNAME/bfhl-api
   ```

2. **Deployed API URL** (after deployment)
   ```
   Vercel: https://your-project.vercel.app
   Railway: https://your-app.up.railway.app
   Render: https://your-app.onrender.com
   or ngrok: https://xxxx-xxxx-xxxx.ngrok.io
   ```

3. **Test the Deployed API**
   ```bash
   curl https://your-deployed-url/health
   ```

---

## Common Git Commands Reference

| Command | Purpose |
|---------|---------|
| `git init` | Initialize repository |
| `git add .` | Stage all changes |
| `git commit -m "message"` | Commit changes |
| `git push origin main` | Push to GitHub |
| `git pull origin main` | Pull latest changes |
| `git status` | Check file status |
| `git log` | View commit history |
| `git branch` | List branches |
| `git checkout -b branch-name` | Create new branch |

---

## Troubleshooting Git Issues

### Authentication Error
```bash
# Setup personal access token authentication
git config --global credential.helper osxkeychain
# Then push and enter your GitHub token as password
```

### Already Exists Error
```bash
# If origin already exists
git remote set-url origin https://github.com/USERNAME/bfhl-api.git
```

### Wrong Email in Commits
```bash
git config --global user.email "correct_email@gmail.com"
git config --global user.name "Correct Name"
```

### Need to Change Master to Main
```bash
git branch -M main
git push -u origin main
```

---

## File that SHOULD NOT be Committed

Verify these are in `.gitignore`:
- `.env` (contains API keys)
- `venv/` (virtual environment)
- `__pycache__/` (Python cache)
- `.DS_Store` (Mac files)

Your actual API key stays local only! ✓

---

## GitHub Pages (Optional - for Documentation)

To host your API documentation:

1. Create `docs/` folder in repository
2. Add `index.html` with API docs
3. Go to Settings > Pages
4. Select "main branch /docs folder"
5. Your docs will be at `https://username.github.io/bfhl-api`

---

## Integration with Deployment Platforms

### Vercel
- Automatically detects GitHub repo
- Auto-deploys on `git push`
- No additional git setup needed

### Railway
- Connect GitHub account
- Select repository
- Auto-deploys on new commits

### Render
- Connect GitHub account
- Select repository
- Can enable auto-deploy on push

---

## Additional Resources

- GitHub Docs: https://docs.github.com
- Git Tutorial: https://git-scm.com/book
- GitHub CLI: https://cli.github.com
