# Personal To-Do List Application

A simple **command-line To-Do List application** built in Python.  
It allows users to add, view, edit, delete, and mark tasks as completed.  
All tasks are saved in a JSON file so your progress is stored between sessions.

---

## Features
- Add tasks with **title, description, and category**
- View all tasks with status (Completed / Pending)
- Edit existing tasks (title, description, category)
- Delete tasks
- Mark tasks as completed
- Save tasks to `tasks.json` and reload them automatically

---

## Project Structure
/todo_app
├── todo.py # Main application logic
├── tasks.json # Auto-created JSON file to store tasks
└── README.md # Project documentation

---

## Setup Instructions
### 1. Install Python.
### 2. Clone or Download this Project
git clone https://github.com/PriyaChandra7/todo_app.git
cd todo_app
### 3. Run the Application
python todo.py

---


## Usage Example


Personal To-Do List Menu
1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Edit Task
5. Delete Task
6. Save and Exit
Enter your choice (1-6): 1
Enter task title: finish course
Enter task description: mongodb
Enter task category: urgent
Task added successfully!

---

## Future Improvements

-> Build a GUI version with Tkinter
-> Add due dates and reminders
-> Filter tasks by category or completion status
-> Store tasks in SQLite database for larger projects

---

## Author

Priya Chandra
Email: priyachandra1728@gmail.com
GitHub:https://github.com/PriyaChandra7/

---