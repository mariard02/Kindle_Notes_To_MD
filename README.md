# Kindle Notes to Markdown 📚

Easily convert your Kindle highlights and notes into Markdown files. This app provides a simple Tkinter-based GUI to select books, filter titles, and save your notes as `.md` files.

---

## Requirements

- Python 3.12 or higher
- Libraries listed in `pyproject.toml`

---

## Installation

1. Clone this repository:

```bash
git clone https://github.com/your_username/kindle_notes_to_md.git
cd kindle_notes_to_md
```

2. Install the package in editable mode:
```bash 
pip install -e .
```

This will install the package and add the command `kindle-notes-to-md` to your PATH.

## Usage
Run the application from the terminal:
```bash 
kindle-notes-to-md
```

A window will open with the following functionality:
1. Search Clippings file: Locate your Kindle's My Clippings.txt file.
2. Filter books: Type to filter book titles and quickly find the one you want to export.
3. Select a book from the displayed list.
4. Generate Markdown: Create a Markdown file with the highlights from the selected book.
5. Select folder to save file: Choose the folder where the .md file will be saved.
6. Save: The file will be saved with the name of the selected book.

## ⚠️ Warnings
- The clippings file is expected at the default path: `/Volumes/NO NAME/documents/My Clippings.txt`. You can modify file_path in `main.py` if your file is in a different location.
- This project uses Tkinter, so it only works locally (not in a web or Streamlit environment).