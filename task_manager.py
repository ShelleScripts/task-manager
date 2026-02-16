import sqlite3
print("Program starting...")


#-----------    DATABASE SETUP-----------
conn = sqlite3.connect("tasks.db")
c = conn.cursor()

c.execute('''CREATE TABLE IF NOT EXISTS tasks
                     (id INTEGER PRIMARY KEY AUTOINCREMENT,
                      task TEXT NOT NULL,
                      due_date TEXT,
                      completed INTEGER DEFAULT 0
          )''')
conn.commit()


#-------------------- APP FUNCTIONS -----------------
def add_task():
    task = input("Enter a new task: ")
    due_date=input("Enter a due date[in the format(YYYY-MM-DD)]:")

    c.execute(
        "INSERT INTO tasks (task,due_date) VALUES (?,?)",
        (task,due_date)

    )
    conn.commit()
    print("Task added successfully!")

def view_tasks():
    c.execute("SELECT * FROM tasks")
    tasks = c.fetchall()

    if len(tasks)== 0:
        print("\nNo tasks found\n")
        return
    
    else:
        print("Your Tasks...")
        for task in tasks :
            status = "✅" if task[3] == 1 else "❌"
            print(f"{task[0]}. {task[1]} (Due:{task[2]}[{status}]")

    print()

def completed_tasks():
    task_ID=input("Enter task ID you wish to update:")

    if not task_ID.isdigit():
        print("Enter a valid number")
    
    c.execute(
        "UPDATE tasks SET completed = 1 WHERE id=?",
        (task_ID,)
    )

    conn.commit()
    print("Task marked as completed\n")

def delete_tasks():
    task_ID=input("Enter the task id you wish to delete:")

    c.execute("DELETE FROM tasks  WHERE id = ?",
              (task_ID,))
    
    conn.commit()
    print("Task successfully deleted")


#--------------------MAIN MENU-----------------

def show_menu():
    print("1. Add task" 
           "\n2. View tasks" \
           "\n3. Update task" \
           "\n4. Delete task" \
           "\n5. Exit")

    

while True:
    show_menu()
    choice = input("Enter your choice: ")
    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        completed_tasks()
    elif choice == "4":
        delete_tasks()
    elif choice == "5":
        print("Exiting program...")
        break
    else: 
        print("Invalid choice. Please try again.")

conn.close()
 