# Student Productivity Management System

**Name:** Shruti Gupta  
**Roll Number:** 2601201028  
**Course:** BCA in AI and DS (Honours with Research)  
**Subject:** Programming for Problem Solving Using Python  
**University:** K.R. Mangalam University (SOET)

## About the Project
A simple menu-driven Python application to manage student tasks, store records in JSON and CSV files, analyze productivity using **Pandas**, and generate visual charts using **Matplotlib**.

## Features
- **Add, View, Update, Delete & Search Tasks** with task name, description, category (`Academic`, `Personal`, `Project`), priority (`High`, `Medium`, `Low`), due date (`YYYY-MM-DD`), and status (`Pending`, `In Progress`, `Completed`).
- **File Storage:** Automatically saves records in `tasks.json` and `tasks.csv`.
- **Productivity Report (Pandas):** Calculates total tasks, completed/pending/in-progress counts, completion percentage, category-wise count, and priority distribution.
- **Charts (Matplotlib):** Generates 4 PNG charts inside `charts/`:
  - `completed_vs_pending_pie.png`
  - `tasks_by_category.png`
  - `tasks_by_priority.png`
  - `completion_trend.png`
- **Exception Handling:** Handles invalid menu inputs, wrong date formats, invalid categories/priorities, non-numeric IDs, and missing/corrupted JSON files.

## How to Run
```bash
pip install -r requirements.txt
python3 main.py
```
