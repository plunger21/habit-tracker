# Command Cheat Sheet

---

## Habit Tracker App

| Command    | What it does                        |
|------------|-------------------------------------|
| `habits`   | Launch the app from anywhere        |
| `add`      | Add a new habit                     |
| `delete`   | Delete a habit                      |
| `check`    | Mark a habit as done today          |
| `uncheck`  | Unmark a habit for today            |
| `month`    | Toggle between week and month view  |
| `export`   | Save data to a portable file        |
| `import`   | Load data from a file               |
| `help`     | Show all commands inside the app    |
| `quit`     | Exit the app                        |

---

## Git — Saving Your Work

```bash
git add .                        # Stage all changed files
git commit -m "your message"     # Save a snapshot
git push                         # Upload to GitHub
git log                          # View commit history
git status                       # See what has changed
git diff                         # See exact line changes
```

---

## GitHub — SSH Setup (already done)

```bash
ssh-keygen -t ed25519 -C "you@email.com"   # Generate SSH key
cat ~/.ssh/id_ed25519.pub                   # View public key (paste into GitHub)
ssh -T git@github.com                       # Test connection
```

---

## Starting a New Project on GitHub

```bash
cd ~/projects/your-project       # Go to your project folder
git init                         # Start tracking with git
git add .                        # Stage all files
git commit -m "initial commit"   # First snapshot
git remote add origin git@github.com:plunger21/your-repo.git
git push -u origin main          # Push to GitHub
```

---

## Useful Terminal Commands

| Command                  | What it does                        |
|--------------------------|-------------------------------------|
| `ls`                     | List files in current folder        |
| `cd folder`              | Move into a folder                  |
| `cd ..`                  | Go up one folder                    |
| `pwd`                    | Show current folder path            |
| `mkdir name`             | Create a new folder                 |
| `python3 file.py`        | Run a Python script                 |
| `cat file`               | Print a file to the terminal        |
| `source ~/.bashrc`       | Reload terminal settings            |

---

## Key File Locations

| What                        | Where                                          |
|-----------------------------|------------------------------------------------|
| Habit tracker app           | `~/projects/habit-tracker/habit_tracker.py`    |
| Habit tracker data          | `~/.habit_tracker.json`                        |
| Personal scripts (bin)      | `~/bin/`                                       |
| Terminal settings           | `~/.bashrc`                                    |
| SSH private key             | `~/.ssh/id_ed25519`                            |
| SSH public key              | `~/.ssh/id_ed25519.pub`                        |
