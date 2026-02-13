# 🚀 Quick Start Guide - 100 Days of Python

## 📋 Initial Setup (One-time)

### 1. Activate Virtual Environment

**Windows (PowerShell):**
```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
.venv\Scripts\activate.bat
```

**Mac/Linux:**
```bash
source .venv/bin/activate
```

### 2. Install Dependencies (when needed)
```bash
pip install -r requirements.txt
```

### 3. Configure Git Commit Template (Optional)
```bash
git config commit.template .gitmessage
```

---

## 📅 Daily Workflow

### Option 1: Manual Setup

1. **Create new day folder:**
   ```bash
   mkdir DayXX
   ```

2. **Copy templates or create files manually**

3. **Write your code and notes**

4. **Test your code:**
   ```bash
   python DayXX/practice.py
   ```

5. **Commit to Git:**
   ```bash
   git add .
   git commit -m "Day XX - [Topic Name] + practice completed"
   git push
   ```

### Option 2: Automated Setup (Recommended)

1. **Create new day folder automatically:**
   ```bash
   python create_day.py XX
   ```
   *(Replace XX with day number, e.g., 3 for Day03)*

2. **Open the files and start coding:**
   - Edit `DayXX/notes.md` - Document your learnings
   - Edit `DayXX/practice.py` - Write your code

3. **Run your code:**
   ```bash
   python DayXX/practice.py
   ```

4. **Commit and push:**
   ```bash
   git add .
   git commit -m "Day XX - [Topic Name] + practice completed"
   git push
   ```

---

## 🎯 Daily Checklist

- [ ] Activate virtual environment
- [ ] Create/open today's folder
- [ ] Learn new concept
- [ ] Document in `notes.md`
- [ ] Write practice code in `practice.py`
- [ ] Test the code
- [ ] Commit with proper message
- [ ] Push to GitHub
- [ ] Update progress in README.md

---

## 🔧 Useful Commands

### Git Commands
```bash
# Check status
git status

# View commit history
git log --oneline

# Create a branch for experiments
git checkout -b experiment-dayXX

# Return to main branch
git checkout main
```

### Python Commands
```bash
# Run a Python file
python DayXX/practice.py

# Check Python version
python --version

# Install a package
pip install package-name

# Save installed packages
pip freeze > requirements.txt
```

---

## 💡 Tips for Success

1. **Code at the same time every day** - Build a habit
2. **Start small** - Even 30 minutes counts
3. **Document everything** - Your future self will thank you
4. **Don't skip days** - Consistency is key
5. **Share your progress** - Accountability helps
6. **Review previous days** - Reinforce learning
7. **Build projects** - Apply what you learn

---

## 🆘 Troubleshooting

### Virtual environment not activating?
- Make sure you're in the project directory
- On Windows, you may need to run: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

### Git push rejected?
- First time? You need to set up remote: `git remote add origin <your-repo-url>`
- Then: `git push -u origin main`

### Python command not found?
- Make sure Python is installed: Download from [python.org](https://www.python.org/downloads/)
- Add Python to PATH during installation

---

**Happy Coding! 🐍**
