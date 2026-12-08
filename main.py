import json
import csv
import os
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt

TASKS_FILE = "tasks.json"
CSV_FILE = "tasks.csv"
CHARTS_FOLDER = "charts"

CATEGORIES = ["Academic", "Personal", "Project"]
PRIORITIES = ["High", "Medium", "Low"]
STATUSES = ["Pending", "In Progress", "Completed"]

# Default sample tasks from the student brief
DEFAULT_TASKS = [
    {
        "id": 1,
        "title": "Complete Python assignment",
        "description": "Practice loops, lists, and dictionaries",
        "category": "Academic",
        "priority": "High",
        "due_date": "2026-12-05",
        "status": "Completed",
        "completed_date": "2026-12-03"
    },
    {
        "id": 2,
        "title": "Prepare for Maths test",
        "description": "Revise probability and matrices",
        "category": "Academic",
        "priority": "High",
        "due_date": "2026-12-06",
        "status": "Pending",
        "completed_date": ""
    },
    {
        "id": 3,
        "title": "Complete ML project",
        "description": "Clean dataset and run baseline model",
        "category": "Project",
        "priority": "Medium",
        "due_date": "2026-12-08",
        "status": "In Progress",
        "completed_date": ""
    },
    {
        "id": 4,
        "title": "Read a book",
        "description": "Read two chapters in the evening",
        "category": "Personal",
        "priority": "Low",
        "due_date": "2026-12-10",
        "status": "Pending",
        "completed_date": ""
    },
    {
        "id": 5,
        "title": "Revise SQL",
        "description": "Practice joins and group by queries",
        "category": "Academic",
        "priority": "Medium",
        "due_date": "2026-12-07",
        "status": "Completed",
        "completed_date": "2026-12-04"
    }
]


def load_tasks():
    if not os.path.exists(TASKS_FILE):
        save_tasks(DEFAULT_TASKS)
        return list(DEFAULT_TASKS)

    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        if type(data) != list:
            print("File format wrong. Starting fresh.")
            return []
        clean_data = []
        for item in data:
            if type(item) == dict and "title" in item and "status" in item:
                clean_data.append(item)
        return clean_data
    except Exception as e:
        print("Error reading tasks file:", e)
        return []


def save_tasks(tasks):
    try:
        with open(TASKS_FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=2)

        columns = ["id", "title", "description", "category", "priority", "due_date", "status", "completed_date"]
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=columns)
            writer.writeheader()
            for t in tasks:
                writer.writerow({col: t.get(col, "") for col in columns})
    except Exception as e:
        print("Error saving tasks:", e)


def check_date(date_text):
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def get_next_id(tasks):
    if len(tasks) == 0:
        return 1
    highest = 0
    for t in tasks:
        if t.get("id", 0) > highest:
            highest = t["id"]
    return highest + 1


def add_task(tasks):
    print("\n--- Add New Task ---")
    title = input("Task name: ").strip()
    while title == "":
        print("Task name cannot be empty.")
        title = input("Task name: ").strip()

    description = input("Description: ").strip()

    category = input("Category (Academic / Personal / Project): ").strip().title()
    while category not in CATEGORIES:
        print("Invalid category! Choose Academic, Personal, or Project.")
        category = input("Category (Academic / Personal / Project): ").strip().title()

    priority = input("Priority (High / Medium / Low): ").strip().title()
    while priority not in PRIORITIES:
        print("Invalid priority! Choose High, Medium, or Low.")
        priority = input("Priority (High / Medium / Low): ").strip().title()

    due_date = input("Due date (YYYY-MM-DD): ").strip()
    while not check_date(due_date):
        print("Invalid date! Use YYYY-MM-DD format (e.g. 2026-12-10).")
        due_date = input("Due date (YYYY-MM-DD): ").strip()

    status = input("Status (Pending / In Progress / Completed): ").strip().title()
    while status not in STATUSES:
        print("Invalid status! Choose Pending, In Progress, or Completed.")
        status = input("Status (Pending / In Progress / Completed): ").strip().title()

    completed_date = ""
    if status == "Completed":
        completed_date = datetime.now().strftime("%Y-%m-%d")

    task = {
        "id": get_next_id(tasks),
        "title": title,
        "description": description,
        "category": category,
        "priority": priority,
        "due_date": due_date,
        "status": status,
        "completed_date": completed_date
    }
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully! ID:", task["id"])


def view_tasks(tasks):
    print("\n--- All Tasks ---")
    if len(tasks) == 0:
        print("No tasks found.")
        return

    print(f"{'ID':<4} {'Task Name':<27} {'Category':<10} {'Priority':<8} {'Due Date':<12} {'Status':<12}")
    print("-" * 75)
    for t in tasks:
        print(f"{t['id']:<4} {t['title'][:25]:<27} {t['category']:<10} {t['priority']:<8} {t['due_date']:<12} {t['status']:<12}")
        if t.get("description"):
            print("     Note:", t["description"])


def update_task(tasks):
    print("\n--- Update Task ---")
    if len(tasks) == 0:
        print("No tasks to update.")
        return

    try:
        tid = int(input("Enter Task ID to update: ").strip())
    except ValueError:
        print("Invalid ID! Please enter a number.")
        return

    found = None
    for t in tasks:
        if t["id"] == tid:
            found = t
            break

    if found is None:
        print("Task ID not found.")
        return

    print("Press Enter to keep old value.")
    new_title = input(f"Task name [{found['title']}]: ").strip()
    if new_title != "":
        found["title"] = new_title

    new_desc = input(f"Description [{found['description']}]: ").strip()
    if new_desc != "":
        found["description"] = new_desc

    new_cat = input(f"Category (Academic/Personal/Project) [{found['category']}]: ").strip().title()
    if new_cat != "":
        if new_cat in CATEGORIES:
            found["category"] = new_cat
        else:
            print("Invalid category, keeping old value.")

    new_prio = input(f"Priority (High/Medium/Low) [{found['priority']}]: ").strip().title()
    if new_prio != "":
        if new_prio in PRIORITIES:
            found["priority"] = new_prio
        else:
            print("Invalid priority, keeping old value.")

    new_due = input(f"Due date (YYYY-MM-DD) [{found['due_date']}]: ").strip()
    if new_due != "":
        if check_date(new_due):
            found["due_date"] = new_due
        else:
            print("Invalid date, keeping old value.")

    new_status = input(f"Status (Pending/In Progress/Completed) [{found['status']}]: ").strip().title()
    if new_status != "":
        if new_status in STATUSES:
            found["status"] = new_status
            if new_status == "Completed" and found["completed_date"] == "":
                found["completed_date"] = datetime.now().strftime("%Y-%m-%d")
            elif new_status != "Completed":
                found["completed_date"] = ""
        else:
            print("Invalid status, keeping old value.")

    save_tasks(tasks)
    print("Task updated!")


def delete_task(tasks):
    print("\n--- Delete Task ---")
    if len(tasks) == 0:
        print("No tasks to delete.")
        return

    try:
        tid = int(input("Enter Task ID to delete: ").strip())
    except ValueError:
        print("Invalid ID! Please enter a number.")
        return

    for t in tasks:
        if t["id"] == tid:
            tasks.remove(t)
            save_tasks(tasks)
            print("Task deleted!")
            return

    print("Task ID not found.")


def search_task(tasks):
    print("\n--- Search Task ---")
    if len(tasks) == 0:
        print("No tasks available.")
        return

    word = input("Enter keyword to search: ").strip().lower()
    if word == "":
        print("Keyword cannot be empty.")
        return

    count = 0
    for t in tasks:
        if (word in t["title"].lower() or
            word in t.get("description", "").lower() or
            word in t["category"].lower() or
            word in t["status"].lower()):
            print(f"#{t['id']} | {t['title']} | {t['category']} | {t['priority']} | {t['due_date']} | {t['status']}")
            count += 1

    if count == 0:
        print("No matching task found.")


def productivity_report(tasks):
    print("\n========= PRODUCTIVITY REPORT =========")
    if len(tasks) == 0:
        print("No tasks available for report.")
        return

    df = pd.DataFrame(tasks)
    total = len(df)
    completed = len(df[df["status"] == "Completed"])
    pending = len(df[df["status"] == "Pending"])
    in_progress = len(df[df["status"] == "In Progress"])
    percent = round((completed / total) * 100, 1)

    print("Total Tasks          :", total)
    print("Completed Tasks      :", completed)
    print("Pending Tasks        :", pending)
    print("In Progress Tasks    :", in_progress)
    print("Completion Percentage:", f"{percent}%")

    print("\nCategory-wise Tasks:")
    for cat, val in df["category"].value_counts().items():
        print(f"  {cat:<12}: {val}")

    print("\nCompleted Tasks by Category:")
    comp_df = df[df["status"] == "Completed"]
    if len(comp_df) == 0:
        print("  None")
    else:
        for cat, val in comp_df["category"].value_counts().items():
            print(f"  {cat:<12}: {val}")

    print("\nPriority Distribution:")
    for prio in PRIORITIES:
        cnt = len(df[df["priority"] == prio])
        print(f"  {prio:<12}: {cnt}")
    print("=======================================")


def generate_charts(tasks):
    print("\n--- Generating Charts ---")
    if len(tasks) == 0:
        print("No tasks available to make charts.")
        return

    os.makedirs(CHARTS_FOLDER, exist_ok=True)
    df = pd.DataFrame(tasks)

    # 1. Pie Chart: Completed vs Pending/In Progress
    comp = len(df[df["status"] == "Completed"])
    rem = len(df[df["status"] != "Completed"])
    plt.figure(figsize=(6, 6))
    plt.pie([comp, rem], labels=["Completed", "Pending / In Progress"], autopct="%1.1f%%", startangle=90, colors=["#4CAF50", "#2196F3"])
    plt.title("Completed vs Pending Tasks")
    plt.savefig(os.path.join(CHARTS_FOLDER, "completed_vs_pending_pie.png"), bbox_inches="tight")
    plt.close()

    # 2. Bar Chart: Tasks by Category
    plt.figure(figsize=(7, 4))
    df["category"].value_counts().plot(kind="bar", color=["#2196F3", "#4CAF50", "#FF9800"])
    plt.title("Tasks by Category")
    plt.xlabel("Category")
    plt.ylabel("Number of Tasks")
    plt.xticks(rotation=0)
    plt.savefig(os.path.join(CHARTS_FOLDER, "tasks_by_category.png"), bbox_inches="tight")
    plt.close()

    # 3. Bar Chart: Tasks by Priority
    prio_counts = df["priority"].value_counts().reindex(PRIORITIES, fill_value=0)
    plt.figure(figsize=(6, 4))
    prio_counts.plot(kind="bar", color=["#F44336", "#FF9800", "#607D8B"])
    plt.title("Tasks by Priority")
    plt.xlabel("Priority")
    plt.ylabel("Number of Tasks")
    plt.xticks(rotation=0)
    plt.savefig(os.path.join(CHARTS_FOLDER, "tasks_by_priority.png"), bbox_inches="tight")
    plt.close()

    # 4. Line Chart: Task Completion Over Time
    dated = df[df["completed_date"] != ""]
    if len(dated) > 0:
        trend = dated.groupby("completed_date").size().sort_index()
        plt.figure(figsize=(7, 4))
        trend.plot(kind="line", marker="o", color="#4CAF50")
        plt.title("Task Completion Over Time")
        plt.xlabel("Date")
        plt.ylabel("Tasks Completed")
        plt.xticks(rotation=20)
        plt.savefig(os.path.join(CHARTS_FOLDER, "completion_trend.png"), bbox_inches="tight")
        plt.close()

    print("All charts saved inside the 'charts/' folder!")


def main():
    tasks = load_tasks()
    while True:
        print("\n====================================")
        print("    PRODUCTIVITY MANAGEMENT SYSTEM")
        print("====================================")
        print("1. Add New Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Search Task")
        print("6. View Productivity Report")
        print("7. Generate Charts")
        print("8. Exit")
        print("====================================")

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            search_task(tasks)
        elif choice == "6":
            productivity_report(tasks)
        elif choice == "7":
            generate_charts(tasks)
        elif choice == "8":
            save_tasks(tasks)
            print("Tasks saved. Exiting program.")
            break
        else:
            print("Invalid choice! Please enter 1 to 8.")


if __name__ == "__main__":
    main()
