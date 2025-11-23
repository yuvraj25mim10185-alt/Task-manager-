import json
import os
from datetime import datetime
from typing import Optional

# Define the file where tasks will be stored
TASK_FILE = 'tasks.json'

class TaskManager:
    
    def __init__(self):
        # Initialize tasks list and load existing tasks from file
        self.tasks = []
        self._load_tasks()

    def _load_tasks(self):
        
        if os.path.exists(TASK_FILE):
            try:
                with open(TASK_FILE, 'r') as f:
                    content = f.read()
                    if content:
                        self.tasks = json.loads(content)
            except json.JSONDecodeError:
                print("Warning: Could not decode tasks file. Starting with an empty list.")
                self.tasks = []
        else:
            print("No existing tasks file found. Starting a new task list.")

    def _save_tasks(self):
        
        try:
            with open(TASK_FILE, 'w') as f:
                json.dump(self.tasks, f, indent=4)
        except IOError as e:
            print(f"Error saving tasks to file: {e}")

    def add_task(self, title, reminder_date=None):
       
        if not title:
            print("Task title cannot be empty.")
            return

        new_task = {
            # Assign a new ID based on the current length, which is simple for this CLI
            'id': len(self.tasks) + 1,
            'title': title,
            'completed': False,
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            # NEW: Add reminder field
            'reminder': reminder_date  
        }
        self.tasks.append(new_task)
        self._save_tasks()
        print(f"\n[SUCCESS] Task '{title}' added.")
        if reminder_date:
            print(f"[REMINDER] Set for: {reminder_date}")

    def view_tasks(self, filter_status=None):

        tasks_to_display = self.tasks
        current_time = datetime.now()
        
        # --- Filtering Logic ---
        if filter_status == 'pending':
            tasks_to_display = [t for t in self.tasks if not t['completed']]
            print("\n--- PENDING Tasks ---")
        elif filter_status == 'completed':
            tasks_to_display = [t for t in self.tasks if t['completed']]
            print("\n--- COMPLETED Tasks ---")
        elif filter_status == 'reminder_due':
            # Check for tasks with a reminder that has passed and is not completed
            due_tasks = []
            for t in self.tasks:
                if t.get('reminder') and not t['completed']:
                    try:
                        reminder_time = datetime.strptime(t['reminder'], '%Y-%m-%d %H:%M')
                        if reminder_time <= current_time:
                            due_tasks.append(t)
                    except ValueError:
                        # Handle improperly formatted reminder dates
                        continue
            tasks_to_display = due_tasks
            print("\n--- REMINDER DUE Tasks ---")
        else:
            print("\n--- ALL Tasks ---")

        # --- Display Logic ---
        if not tasks_to_display:
            if filter_status:
                print(f"[INFO] No {filter_status} tasks found.")
            else:
                print("[INFO] Your task list is empty. Time to add something!")
            print("-------------------\n")
            return

        for i, task in enumerate(tasks_to_display):
            status = "✓ DONE" if task['completed'] else "☐ PENDING"
            
            # Reminder Display Logic
            reminder_info = ""
            if task.get('reminder'):
                reminder_str = task['reminder']
                try:
                    reminder_dt = datetime.strptime(reminder_str, '%Y-%m-%d %H:%M')
                    if not task['completed'] and reminder_dt <= current_time:
                        reminder_info = "🔔 REMINDER DUE!"
                    else:
                        reminder_info = f"⏰ {reminder_str}"
                except ValueError:
                    reminder_info = "⏰ Invalid Date"

            print(f"[{i + 1}] {status} | {reminder_info:<20} | Task: {task['title']}")
        print("-------------------\n")
        return tasks_to_display

    def set_reminder(self, index, reminder_date: Optional[str]):
        
        try:
            task_index = int(index) - 1
            if 0 <= task_index < len(self.tasks):
                task = self.tasks[task_index]
                
                # Input validation for reminder_date
                if reminder_date:
                    try:
                        # Validate and standardize the format
                        datetime.strptime(reminder_date, '%Y-%m-%d %H:%M')
                        task['reminder'] = reminder_date
                        self._save_tasks()
                        print(f"\n[SUCCESS] Reminder for '{task['title']}' set to: {reminder_date}")
                    except ValueError:
                        print("\n[ERROR] Invalid date/time format. Use YYYY-MM-DD HH:MM (e.g., 2025-12-31 18:30).")
                else:
                    # Clear the reminder if no date is provided
                    task['reminder'] = None
                    self._save_tasks()
                    print(f"\n[SUCCESS] Reminder for '{task['title']}' cleared.")
            else:
                print("\n[ERROR] Invalid task number.")
        except ValueError:
            print("\n[ERROR] Please enter a valid number for the task index.")
            
    # Existing methods (complete_task, edit_task, delete_task, clear_completed_tasks) 
    # remain the same, but the task object now includes the 'reminder' field.
    # No changes needed in those methods.
    
    # ... (Keep the rest of the existing methods below: complete_task, edit_task, delete_task, clear_completed_tasks)
    
    def complete_task(self, index):
        
        try:
            task_index = int(index) - 1
            if 0 <= task_index < len(self.tasks):
                task = self.tasks[task_index]
                if task['completed']:
                    print(f"\n[INFO] Task '{task['title']}' is already completed.")
                else:
                    task['completed'] = True
                    self._save_tasks()
                    print(f"\n[SUCCESS] Task '{task['title']}' marked as completed.")
            else:
                print("\n[ERROR] Invalid task number.")
        except ValueError:
            print("\n[ERROR] Please enter a valid number for the task index.")

    def edit_task(self, index, new_title):
        
        if not new_title:
            print("New task title cannot be empty.")
            return

        try:
            task_index = int(index) - 1
            if 0 <= task_index < len(self.tasks):
                original_title = self.tasks[task_index]['title']
                self.tasks[task_index]['title'] = new_title
                self._save_tasks()
                print(f"\n[SUCCESS] Task '{original_title}' updated to: '{new_title}'.")
            else:
                print("\n[ERROR] Invalid task number.")
        except ValueError:
            print("\n[ERROR] Please enter a valid number for the task index.")


    def delete_task(self, index):
        
        try:
            task_index = int(index) - 1
            if 0 <= task_index < len(self.tasks):
                deleted_task = self.tasks.pop(task_index)
                for i, task in enumerate(self.tasks):
                    task['id'] = i + 1
                self._save_tasks()
                print(f"\n[SUCCESS] Task '{deleted_task['title']}' was deleted.")
            else:
                print("\n[ERROR] Invalid task number.")
        except ValueError:
            print("\n[ERROR] Please enter a valid number for the task index.")

    def clear_completed_tasks(self):
        
        initial_count = len(self.tasks)
        self.tasks = [t for t in self.tasks if not t['completed']]
        deleted_count = initial_count - len(self.tasks)
        
        if deleted_count > 0:
            for i, task in enumerate(self.tasks):
                task['id'] = i + 1
            self._save_tasks()
            print(f"\n[SUCCESS] Cleared {deleted_count} completed tasks.")
        else:
            print("\n[INFO] No completed tasks to clear.")


def display_menu():
    
    print("====================================")
    print("      Python CLI Task Manager")
    print("====================================")
    print("1. Add New Task")
    print("2. View All Tasks")
    print("3. Mark Task as Complete")
    print("4. Edit Task Title")
    print("5. Set/Clear Task Reminder") # NEW OPTION
    print("6. Delete Task (by index)")
    print("7. Filter/Clean Tasks") 
    print("8. Exit")
    print("------------------------------------")

def display_filter_menu():
    
    print("\n--- Filter and Clean Options ---")
    print("1. View Pending Tasks")
    print("2. View Completed Tasks")
    print("3. View Reminder-Due Tasks") # NEW OPTION
    print("4. Clear All Completed Tasks")
    print("5. Back to Main Menu")
    print("--------------------------------")

def main():
   
    manager = TaskManager()

    while True:
        display_menu()
        choice = input("Enter your choice (1-8): ")

        if choice == '1':
            title = input("Enter the title of the new task: ")
            manager.add_task(title)

        elif choice == '2':
            manager.view_tasks()

        elif choice == '3':
            manager.view_tasks()
            if manager.tasks:
                task_index = input("Enter the number of the task to complete: ")
                manager.complete_task(task_index)
        
        elif choice == '4':
            manager.view_tasks()
            if manager.tasks:
                task_index = input("Enter the number of the task to edit: ")
                new_title = input("Enter the new title for the task: ")
                manager.edit_task(task_index, new_title)

        # NEW: Set/Clear Reminder
        elif choice == '5':
            manager.view_tasks()
            if manager.tasks:
                task_index = input("Enter the number of the task to set/clear reminder for: ")
                # The YYYY-MM-DD HH:MM format is used for easy comparison
                reminder_date = input("Enter reminder date/time (YYYY-MM-DD HH:MM) or leave blank to clear: ")
                manager.set_reminder(task_index, reminder_date.strip())
        
        elif choice == '6':
            manager.view_tasks()
            if manager.tasks:
                task_index = input("Enter the number of the task to delete: ")
                manager.delete_task(task_index)
            
        elif choice == '7':
            while True:
                display_filter_menu()
                filter_choice = input("Enter your choice (1-5): ")

                if filter_choice == '1':
                    manager.view_tasks(filter_status='pending')
                elif filter_choice == '2':
                    manager.view_tasks(filter_status='completed')
                elif filter_choice == '3':
                    manager.view_tasks(filter_status='reminder_due') # NEW Filter
                elif filter_choice == '4':
                    manager.clear_completed_tasks()
                elif filter_choice == '5':
                    break 
                else:
                    print("\n[ERROR] Invalid choice. Please enter a number between 1 and 5.")
                
                if filter_choice in ['1', '2', '3', '4']:
                    input("Press Enter to continue...")


        elif choice == '8':
            print("\nThank you for using the Task Manager. Goodbye! 👋")
            break

        else:
            print("\n[ERROR] Invalid choice. Please enter a number between 1 and 8.")

        # Pause only for direct actions in the main menu
        if choice in ['1', '3', '4', '5', '6']:
            input("Press Enter to continue...")

if __name__ == "__main__":
    main()
