
# Automated File Organizer

## Project Overview
A Python-based desktop automation utility that organizes cluttered directories by automatically identifying file extensions and moving files into appropriate category folders.

## Features
- Scans files in a selected directory.
- Identifies file extensions automatically.
- Creates category folders dynamically.
- Organizes files into Documents, Images, Videos, Archives, and Code.
- Prevents overwriting files with duplicate names.
- Handles permission and operating-system errors.
- Skips unsupported file types.
- Displays an execution summary.

## Technologies Used
- Python 3
- os module
- shutil module
- pathlib module

## Project Structure

```text
Task-3-File-Organizer/
│
├── organizer.py
└── README.md
```

## How to Run

1. Make sure Python 3 is installed.
2. Open the project folder in VS Code.
3. Run:

   `python organizer.py`

4. Enter the directory path you want to organize.
5. The program automatically creates category folders and moves supported files.

## Supported Categories

| Category | File Extensions |
|---|---|
| Documents | PDF, DOC, DOCX, TXT, XLSX, PPTX |
| Images | JPG, JPEG, PNG, GIF, SVG |
| Videos | MP4, MKV, MOV, AVI |
| Archives | ZIP, RAR, 7Z, TAR |
| Code | PY, JAVA, C, CPP, HTML, CSS, JS |

## Testing
The application was tested using sample files with different extensions.

Test results:
- Total files found: 6
- Files moved: 5
- Files skipped: 1
- Errors encountered: 0

Duplicate filenames were handled by generating unique filenames.

## Author
Muddada Likhitha
