# 📓 Personal Journal Manager

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![CLI](https://img.shields.io/badge/Interface-CLI-green)
![OOP](https://img.shields.io/badge/Paradigm-OOP-orange)
![License](https://img.shields.io/badge/License-Educational-lightgrey)

## 📖 Project Description

**Personal Journal Manager** is a menu-driven Python CLI application designed to help users maintain a personal digital journal with persistent local storage. Built using Object-Oriented Programming (OOP) principles, the application automatically timestamps every entry, supports case-insensitive keyword and date searching, and safely manages journal records inside a local text file (`journal.txt`). It serves as a clean, practical demonstration of Python file handling, exception management, and modular class design.

## ✨ Features

* 📝 **Add New Journal Entry** with automatic `YYYY-MM-DD HH:MM:SS` timestamps
* 📖 **View All Entries** in a neatly formatted, readable layout
* 🔍 **Search Entries** by keyword or date (case-insensitive matching)
* 🗑️ **Delete All Entries** with a safety confirmation prompt (`yes`/`no`)
* 📂 **Persistent File Storage** using a local text file (`journal.txt`)
* ⚠️ **Exception Handling** for `FileNotFoundError` and `PermissionError`
* 🚪 **Interactive CLI Menu** for smooth navigation and exit

## 🛠️ Technologies & Concepts Used

* **Python 3**
* **Object-Oriented Programming (OOP):** Encapsulated inside the `JournalManager` class
* **File Handling:** Context managers (`with open(...)`) using `"a"` (append) and `"r"` (read) modes
* **Exception Handling:** `try-except` blocks for file access and missing file errors
* **Standard Library Modules:**
  * `datetime` for generating timestamps
  * `os` for file existence checks and deletion (`os.path.exists`, `os.remove`)

## 📥 Installation & Running the Project

### Prerequisites

Make sure you have **Python 3** installed on your computer.

### Steps

1. Download or clone this repository to your local machine.
2. Open your Terminal or Command Prompt inside the project folder.
3. Run the Python script using the following command:

```bash
python "file operator.py"
```

## ▶️ Usage

After starting the program, choose an option from the menu:

1. **Add a New Entry** – Write your journal entry; it is automatically saved with the current date and time.
2. **View All Entries** – Read all saved entries from `journal.txt`.
3. **Search for an Entry** – Enter a keyword or date to find matching journal entries.
4. **Delete All Entries** – Permanently remove all saved entries after confirming `yes`.
5. **Exit** – Close the application.

## 📁 Project Structure

```text
Personal-Journal-Manager/
│
├── file operator.py
├── file operator output.png
├── journal.txt          (auto-generated when an entry is added)
└── README.md
```

## 📸 Screenshots

Here is a screenshot of the application running in the terminal:

![Personal Journal Manager Output](file%20operator%20output.png)

> **Note:** For this screenshot to display properly on GitHub, make sure `file operator output.png` is uploaded in the **same folder** as `README.md`.

## 💻 Sample Output

```text
========== Personal Journal Manager ==========

1. Add a New Entry
2. View All Entries
3. Search for an Entry
4. Delete All Entries
5. Exit

Enter your choice: 1

Enter your journal entry:
Today was a productive day. I learned Python File Handling.

Entry added successfully!

Your Journal Entries:
========================================
[2026-08-06 16:45:30]
Today was a productive day. I learned Python File Handling.
----------------------------------------

Enter keyword or date to search: Python

Matching Entries:
========================================
[2026-08-06 16:45:30]
Today was a productive day. I learned Python File Handling.
----------------------------------------

Are you sure you want to delete all entries? (yes/no): yes
All journal entries have been deleted.

Thank you for using Personal Journal Manager!
```

## 🔄 Flowchart

```text
                    ┌───────────────┐
                    │     START     │
                    └───────┬───────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │  Display Main Menu  │
                 └──────────┬──────────┘
                            │
                            ▼
   ┌───────────┬────────────┼────────────┬────────────┐
   │           │            │            │            │
   ▼           ▼            ▼            ▼            ▼
┌──────┐   ┌───────┐   ┌─────────┐   ┌────────┐   ┌──────┐
│ Add  │   │ View  │   │ Search  │   │ Delete │   │ Exit │
│Entry │   │Entries│   │  Entry  │   │  All   │   └──┬───┘
└──┬───┘   └───┬───┘   └────┬────┘   └───┬────┘      │
   │           │            │            │           ▼
   └───────────┴────────────┴────────────┘      ┌─────────┐
                            │                   │   END   │
                            ▼                   └─────────┘
                 Return to Main Menu
```

## 🚀 Future Improvements

* 💾 Store entries in a structured format like JSON or SQLite
* 🔒 Add password protection / encryption for private entries
* ✏️ Allow editing or deleting individual entries instead of all at once
* 📅 Filter entries by date range
* 🖥️ Build a Graphical User Interface (GUI) using Tkinter
* 📄 Export journal entries to PDF or Markdown

## 👨‍💻 Author

* **Name:** Armin Khareghat
* **Course:** Python Programming / AI-ML Data Science
* **Project:** Personal Journal Manager

## 📄 License

This project is created for educational and learning purposes.