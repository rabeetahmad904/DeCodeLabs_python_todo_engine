from engine.storage import load_tasks, save_tasks

def add_task(title):
    """Processes validation and inserts a new task record into the database."""
    tasks = load_tasks()
    
    # Calculate next Auto-Increment ID
    if tasks:
        next_id = max(task['id'] for task in tasks) + 1
    else:
        next_id = 1
        
    new_task = {
        "id": next_id,
        "title": title
    }
    
    tasks.append(new_task)
    save_tasks(tasks)
    return next_id

def get_all_tasks():
    """Retrieves all task records from the storage layer."""
    return load_tasks()

def delete_task_by_id(target_id):
    """Searches for a record by its primary key and removes it if found."""
    tasks = load_tasks()
    
    record_exists = any(task['id'] == target_id for task in tasks)
    
    if record_exists:
        updated_tasks = [task for task in tasks if task['id'] != target_id]
        save_tasks(updated_tasks)
        return True
    return False