Python CLI Task Manager

A simple command-line Task Manager application built in Python.
It allows users to add, view, edit, delete, filter, and set reminders
for tasks, all stored persistently using a JSON file.

Features

-   Add new tasks
-   View all tasks
-   Mark tasks as completed
-   Edit task titles
-   Delete tasks
-   Set or clear reminders
-   Filter tasks:
    -   Pending tasks
    -   Completed tasks
    -   Reminder-due tasks
-   Persistent storage using tasks.json
-   Menu-driven command-line interface
-   Error handling for invalid inputs

Project Structure

project/ │── task_manager.py │── tasks.json │── README.md

How to Run

1.  Install Python
2.  Run the program using: python task_manager.py

How It Works

Modules used: json, datetime, os, typing
Class: TaskManager
Handles all operations such as loading, saving, adding, editing, and
filtering tasks.

Reminder Format

YYYY-MM-DD HH:MM

Data Storage

All tasks stored in tasks.json file.

Key Learnings

-   File handling
-   CLI design
-   OOP
-   Persistent storage
-   Date/time operations

Future Improvements

-   GUI
-   Priority tagging
-   Search feature
-   CSV/PDF export
-   Notifications

