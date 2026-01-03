# GitHub Setup Instructions

Your project is now ready to be pushed to GitHub! Your **sensitive data (MySQL password and secret key) are protected** and will NOT be uploaded.

## What Has Been Done

✅ **Created `.gitignore`** - Excludes sensitive files (`.env`, `venv/`, etc.)
✅ **Created `.env.example`** - Template for others to configure their environment
✅ **Updated `settings.py`** - Now uses environment variables instead of hardcoded credentials
✅ **Created `README.md`** - Professional documentation for your project
✅ **Created `requirements.txt`** - List of Python dependencies
✅ **Git initialized** - First commit created with all files
✅ **Sensitive data protected** - `.env` file is ignored and won't be uploaded

## Protected Files (NOT uploaded to GitHub)

- `.env` - Contains your actual MySQL password
- `venv/` - Virtual environment
- `__pycache__/` - Python cache files
- `*.pyc` - Compiled Python files
- `db.sqlite3` - Database files
- `/media/` - Uploaded files

## Steps to Push to GitHub

### 1. Create a GitHub Repository

1. Go to https://github.com/new
2. Repository name: `MarketPro` (or any name you prefer)
3. Description: "Modern e-commerce platform built with Django"
4. Set visibility: **Public** or **Private**
5. **DO NOT** check "Add README" (we already have one)
6. Click "Create repository"

### 2. Install python-dotenv

Before running your project, install the required package:

```bash
pip install python-dotenv
```

Or install all requirements:

```bash
pip install -r requirements.txt
```

### 3. Connect and Push to GitHub

After creating your GitHub repository, run these commands:

```bash
# Navigate to your project
cd C:\Projects\MarketPro

# Add GitHub as remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/MarketPro.git

# Verify the remote
git remote -v

# Push to GitHub
git branch -M main
git push -u origin main
```

### Example with actual username:

If your GitHub username is `john123`:

```bash
git remote add origin https://github.com/john123/MarketPro.git
git branch -M main
git push -u origin main
```

## For Collaborators / Other Developers

When someone clones your repository, they need to:

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/MarketPro.git
   cd MarketPro
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create `.env` file from template**
   ```bash
   copy .env.example .env  # Windows
   # or
   cp .env.example .env    # Linux/Mac
   ```

5. **Edit `.env` with their own credentials**
   They need to add their own:
   - MySQL database name
   - MySQL username
   - MySQL password
   - Secret key

6. **Create database and run migrations**
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```

## Verify Security

Before pushing, verify that sensitive data is NOT included:

```bash
# Check what will be pushed
git status

# Verify .env is ignored
git status --ignored | grep .env
```

You should see `.env` in the "Ignored files" section.

## Future Updates

When you make changes to your project:

```bash
# Check what changed
git status

# Add changes
git add .

# Commit with message
git commit -m "Description of changes"

# Push to GitHub
git push
```

## Important Notes

⚠️ **NEVER** commit the `.env` file - it's already in `.gitignore`
⚠️ **ALWAYS** check `git status` before committing
⚠️ **CHANGE** the SECRET_KEY before deploying to production
⚠️ **SET** DEBUG=False in production

## Environment Variables in .env

Your `.env` file contains:
- `SECRET_KEY` - Django secret key (keep secret!)
- `DEBUG` - Debug mode (True for development, False for production)
- `DB_NAME` - Your database name
- `DB_USER` - Your MySQL username
- `DB_PASSWORD` - Your MySQL password (THIS IS NOT UPLOADED!)
- `DB_HOST` - Database host
- `DB_PORT` - Database port

## Troubleshooting

**Problem**: "remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/MarketPro.git
```

**Problem**: Authentication failed
- Use GitHub Personal Access Token instead of password
- Or use GitHub Desktop application

**Problem**: ModuleNotFoundError: No module named 'dotenv'
```bash
pip install python-dotenv
```

## Need Help?

- GitHub Docs: https://docs.github.com/en/get-started
- Django Docs: https://docs.djangoproject.com/

---

Your project is ready for GitHub! 🚀
