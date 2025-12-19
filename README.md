# Smart Productivity Assistant

A Python-based command-line productivity tool designed to reduce procrastination by helping users track tasks, log time, and stay focused using a built-in Pomodoro timer.

This project was created to solve a personal productivity challenge and to gain hands-on experience designing a complete software solution from scratch rather than relying on existing tools.

## Features
- Add tasks with custom categories
- Track time spent and completion status
- Built-in Pomodoro timer for focused study sessions
- Productivity summary including total time, completion rate, and time spent per category
- Persistent data storage using CSV files

## Technical Design
- Tasks are modeled using a custom `Task` class to encapsulate task data and completion state
- A list is used to store and manage all tasks during program execution
- A dictionary aggregates total minutes by category for summary statistics
- CSV file handling is used to save and load task data across program runs
- A synchronous Pomodoro timer is implemented using Python’s `time` module
- Input validation and error handling are implemented using `try/except` blocks

## Key Concepts & Skills Demonstrated
- Object-Oriented Programming (classes, objects, methods)
- Data structures (lists and dictionaries)
- File I/O and data persistence (CSV)
- Control flow (loops and conditional logic)
- Error handling and basic testing with assertions
- Modular program design and separation of concerns

## How to Run
1. Clone or download the repository
2. Run the program using:
   python main.py
