# Datheon Python Programming Internship

This repository contains Python projects completed as part of the Datheon Python Programming Internship.

## Completed Tasks

### Task 1: Hangman Game
A console-based word guessing game where players try to guess a randomly selected word within six attempts.

**Features:**
- Random word selection.
- Six attempts to guess the word.
- ASCII hangman display.
- Prevents repeated guesses from reducing attempts.
- Play-again option.

**Files:** `hangman.py`, `words.txt`

### Task 2: Investment Portfolio Tracker
A Python application that tracks stock investments and calculates portfolio performance.

**Features:**
- Validates stock ticker symbols using an S&P 500 dataset.
- Accepts buying prices and quantities.
- Calculates invested amount and current value.
- Calculates profit/loss and percentage returns.
- Displays a formatted portfolio summary.
- Exports results to a CSV file.

**Folder:** `Task-2-Portfolio-Tracker`

### Task 3: Automated File Organizer
A Python desktop automation utility that organizes cluttered directories by identifying file extensions and moving files into appropriate category folders.

**Features:**
- Scans directories using `os.scandir()`.
- Automatically creates category folders.
- Organizes Documents, Images, Videos, Archives, and Code.
- Moves files using `shutil.move()`.
- Handles duplicate filenames without overwriting existing files.
- Handles permission and operating-system errors.
- Skips unsupported file types.
- Displays an execution summary.

**Folder:** `Task-3-File-Organizer`

## Technologies Used
- Python 3
- File Handling
- CSV
- os, shutil, pathlib
- Git and GitHub

## Repository Structure

```text
Datheon_Python_Programming_Internship/
│
├── hangman.py
├── words.txt
├── README.md
│
├── Task-2-Portfolio-Tracker/
│   ├── portfolio.py
│   ├── constituents.csv
│   ├── portfolio_summary.csv
│   └── README.md
│
└── Task-3-File-Organizer/
    ├── organizer.py
    └── README.md
```

## Author
Muddada Likhitha
