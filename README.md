# Python-Basics

Welcome to my **Python-Basics** repository!  
This repository serves as my personal learning space for documenting Python fundamentals, project setup workflows, cheat sheets, virtual environment isolation, and practical mini-projects.

---

## 📂 Repository Structure

```text
Python-Basics/
├── app/
│   ├── app.py              # macOS menu bar productivity app (Pomodoro, water tracker, notes)
│   ├── uhr_icon.png        # Menu bar icon for the app
│   └── .gitignore          # Local environment exclusions
├── Basic_Project_Setup.md  # Step-by-step guide for starting a Python project (VS Code & macOS)
├── .gitignore              # Global Python ignore rules
└── README.md
```

---

## 🧭 What's Inside

- **Project Setup & Workflow:** [`Basic_Project_Setup.md`](./Basic_Project_Setup.md) walks through creating a new Python project from scratch on macOS with VS Code, initializing Git, isolating dependencies with `venv`, generating `requirements.txt`, and pushing to GitHub.
- **Mini-Project (`app/app.py`):** A macOS menu bar productivity app built with [`rumps`](https://github.com/jaredks/rumps) featuring:
  - ⏱️ **Pomodoro Timer** (25-minute countdown in the menu bar with start/pause, reset, and completion notification)
  - 💧 **Water Intake Tracker** (simple click counter + reset)
  - 📝 **Quick Notes** (add, view, and clear notes saved locally in `meine_notizen.txt`)

---

## 🛠️ Getting Started with Python

### 1. Check / Install Python
- **macOS:** Python can be installed via [python.org](https://www.python.org/) or Homebrew (`brew install python`).
- **Linux:** Install via your package manager (e.g., `sudo apt install python3`).
- **Windows:** Download the installer from [python.org](https://www.python.org/) and check **"Add Python to PATH"**.

Verify your installation:
```bash
python3 --version
```

### 2. Clone This Repository
```bash
git clone https://github.com/lukescriptsf/Python-Basics.git
cd Python-Basics
```

### 3. Set Up a Virtual Environment (Recommended)
Isolate dependencies per project using `venv`:

```bash
# Create a virtual environment
python3 -m venv venv

# Activate on macOS / Linux
source venv/bin/activate

# Activate on Windows (Command Prompt)
# venv\Scripts\activate.bat

# Activate on Windows (PowerShell)
# .\venv\Scripts\Activate.ps1
```

---

## 🚀 Running the Menu Bar App (`app/app.py`)

> **Note:** The app uses `rumps`, which is specific to **macOS**. Run it from inside the `app/` directory so it can find `uhr_icon.png`.

```bash
cd app
python3 -m venv venv
source venv/bin/activate
pip install rumps
python3 app.py
```

---

## 🎯 Learning Roadmap

- [ ] **Core Concepts:** List comprehensions, generators, decorators, and error handling (`try`/`except`)
- [ ] **Object-Oriented Programming (OOP):** Classes, inheritance, and clean code structure
- [ ] **Working with Data:** Reading/writing JSON, CSV, and calling APIs (`requests`)
- [ ] **Automation & Scripting:** File system operations (`pathlib`, `os`) and CLI tools (`argparse`)
- [ ] **Environment & Tooling:** Virtual environments (`venv`), dependency management, and testing (`pytest`)
