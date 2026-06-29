from engine.actions import add_task, get_all_tasks, delete_task_by_id

def main():
    print("=== DECODELABS TODO ENGINE v4.0 (Modular Enterprise) ===")
    
    while True:
        print("\n1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Exit")
        
        choice = input("Select an option: ").strip()
        
        if choice == "1":
            title = input("Enter task title: ").strip()
            if not title:
                print("[!] Error: Task title cannot be empty.")
                continue
            
            new_id = add_task(title)
            print(f"[*] Success: Task '[ID: {new_id}] {title}' committed to database.")
            
        elif choice == "2":
            tasks = get_all_tasks()
            if not tasks:
                print("[i] Database table is empty. No records found.")
                continue
            
            print("\n" + "="*35)
            print(f"{'ID':<5} | {'TASK TITLE':<25}")
            print("="*35)
            for task in tasks:
                print(f"{task['id']:<5} | {task['title']:<25}")
            print("="*35)
            
        elif choice == "3":
            tasks = get_all_tasks()
            if not tasks:
                print("[!] Error: No tasks available to delete.")
                continue
                
            try:
                target_id = int(input("Enter Task ID to delete: ").strip())
            except ValueError:
                print("[!] Error: Invalid Input. ID must be a numeric integer.")
                continue
            
            was_deleted = delete_task_by_id(target_id)
            if was_deleted:
                print(f"[*] Success: Record ID {target_id} has been permanently purged.")
            else:
                print(f"[!] Error: Record ID {target_id} not found in the database.")
            
        elif choice == "4":
            print("Shutting down engine gracefully. Session terminated.")
            break
        else:
            print("[!] Invalid selection. Please choose an option between 1 and 4.")

if __name__ == "__main__":
    main()