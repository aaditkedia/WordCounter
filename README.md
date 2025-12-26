# Word Counter

A Python application with a Tkinter GUI for counting words from text files, PDF files, or manual text input.

## Features

- Count words from text files (.txt)
- Count words from PDF files (.pdf)
- Count words from manually pasted text
- Simple and intuitive GUI

## Requirements

- Python 3.x
- tkinter (usually included with Python)
- pypdf (optional, for PDF support)

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd Word-counter
```

2. Install dependencies (optional, for PDF support):
```bash
pip install pypdf
```

## Usage

Run the application:
```bash
python main.py
```

The application will open a GUI window where you can:
- Browse and select a PDF or TXT file
- Or paste text directly into the text area
- Click "CALCULATE WORD COUNT" to get the word count

## Project Structure

- `main.py` - Entry point of the application
- `backend.py` - Backend logic for word counting and file processing
- `ui.py` - Tkinter GUI implementation

## License

[Add your license here]

