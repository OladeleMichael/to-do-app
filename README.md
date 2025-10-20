# Todo App

A modern task management application built with Python and Tkinter, featuring both CLI and GUI interfaces.

## Features

### GUI Version (todo_gui.py)
- Modern, clean user interface with card-based design
- Add tasks with optional descriptions
- Schedule tasks with date and time
- Click-to-edit functionality
- Delete tasks with confirmation
- Real-time task counter
- Color-coded buttons with hover effects

### CLI Version (main.py)
- Simple command-line interface
- Add, edit, delete, and list tasks
- Menu-driven navigation

## Requirements

- Python 3.x
- tkinter (usually included with Python)
- tkcalendar (for GUI date picker)

## Installation

1. Clone or download this repository
2. Install required packages:
   ```bash
   pip install tkcalendar
   ```

## Usage

### Run the GUI application:
```bash
python todo_gui.py
```

### Run the CLI application:
```bash
python main.py
```

## File Structure

- `todo_gui.py` - GUI application with modern interface
- `main.py` - CLI application entry point
- `utils.py` - Core task management functions for CLI

## GUI Application Guide

1. **Add a Task**: Enter a title (required), optionally add description, date, and time
2. **Edit a Task**: Click on any task in the list to load it into the input fields, modify as needed, then click Update
3. **Delete a Task**: Select a task and click the Delete button
4. **Schedule a Task**: Enable date/time checkboxes to set optional scheduling

## Time Format

Time is entered in 24-hour format (HH:MM):
- Hours: 00-23
- Minutes: 00-59

## License

This project is open source and available for educational purposes.
