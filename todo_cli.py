from datetime import date
import json
import os
import sys

def display_help():
    print("""
# Adding a new task
    add <task_name> 

# Updating and deleting tasks
    task-cli update <task_number> <task_name>
    task-cli delete <task_number>

# Marking a task as in progress or done
    task-cli mark-in-progress <task_number>
    task-cli mark-done <task_number>

# Listing all tasks
    task-cli list

# Listing tasks by status
    task-cli list done
    task-cli list todo
    task-cli list in-progress
 """)

def arg(argument):
    if len(argument) > 1:
        actions = argument[1:]

        return actions
    else:
        print("Insert a command.")
        display_help()
        sys.exit() 

def task_object(task, file):
    id = 0
   
    try:
        with open(file, "r") as f:
            data = json.load(f)
            id = len(data)
    except FileNotFoundError:
        return {
            "id": 0,
            "description": task, #command value.
            "status": "todo",          # "todo" | "in-progress" | "done"
            "createdAt": str(date.today()),
            "updatedAt": str(date.today()),
                
        }

    return {
        "id": id,
        "description": task, #command value.
        "status": "todo",          # "todo" | "in-progress" | "done"
        "createdAt": str(date.today()),
        "updatedAt": str(date.today()),
    }

def add(task, file):
    data = [] 

    if os.path.exists(file): #Check if file exists
        with open(file, "r") as f:
            data = json.load(f)
            
        if isinstance(data, list) and not data:      
            try:
                with open(file, "w") as f:
                    data.append(task)
                    json.dump(data, f, indent=4)
                print("Task added successfully.")
            except json.JSONDecodeError:
                print("The file is not a valid  JSON file or is malformed.")
        else:
            try:
                with open(file, "w") as f:
                    data.append(task)
                    json.dump(data, f, indent=4)
                print("Task added successfully.")
            except json.JSONDecodeError:
                print("The file is not a valid  JSON file or is malformed.")

    else:
        try:
            with open(file, "w") as f:
                data.append(task)
                json.dump(data, f, indent=4)

            print("Task added successfully.")
        except json.JSONDecodeError:
            print("The file is not a valid  JSON file or is malformed.")

def update(id, task_description, file):
    if os.path.exists(file) == False:
        raise FileNotFoundError("File does not exists.")
   
    data = []
    with open(file, "r") as f:
        data = json.load(f)

    try:
        if not data:
            raise ValueError("Nothing to delete. Empty file.")

        data[id]["description"] = task_description
        data[id]["updatedAt"] = str(date.today())

        with open(file, "w") as f:
            json.dump(data, f, indent=4)

        print("Task updated successfully.")
    except ValueError as e:
        print(e)
    except IndexError:
        print("ID does not exists.")


def delete(id, file):
    if os.path.exists(file) == False:
        raise FileNotFoundError("Files does not exists.")

    data = []
    with open(file, "r") as f:
        data = json.load(f)

    try:
        if not data:
            raise ValueError("Nothing to delete. Empty file.")

        for index, item in enumerate(data):
            if item.get("id") == id:
                data.pop(index)

        with open(file, "w") as f:
            json.dump(data, f, indent=4)

        print("ID has been deleted.")

    except ValueError as e:
        print(e)
    except IndexError:
        print("ID does not exists.")

def mark_in_progress(id, file):
    if os.path.exists(file) == False:
        raise FileNotFoundError("Files does not exists.")

    data = []
    with open(file, "r") as f:
        data = json.load(f)

    try:
        if not data:
            raise ValueError("Nothing to mark in progress. Empty file.")

        for index, item in enumerate(data):
            if item.get("id") == id:
                data[index]["status"] = "in-progress"
                data[index]["updatedAt"] = str(date.today())

        with open(file, "w") as f:
            json.dump(data, f, indent=4)

        print("ID has been mark in progress.")

    except ValueError as e:
        print(e)
    except IndexError:
        print("ID does not exists.")

def mark_done(id, file):
    if os.path.exists(file) == False:
        raise FileNotFoundError("File does not exist.")

    data = []
    with open(file, "r") as f:
        data = json.load(f)

    try:
        if not data:
            raise ValueError("Nothing to mark done. Empty file.")

        for index, item in enumerate(data):
            if item.get("id") == id:
                data[index]["status"] = "done"
                data[index]["updatedAt"] = str(date.today())

        with open(file, "w") as f:
            json.dump(data, f, indent=4)

        print("ID has been mark in done.")

    except ValueError as e:
        print(e)
    except IndexError:
        print("ID does not exist.")

def list_tasks(status, file):
    if os.path.exists(file) == False:
        raise FileNotFoundError("File does not exist.")
    
    data = []

    try:
        with open(file, "r") as f:
            data = json.load(f)

        if not data:
            raise ValueError("Nothing to list.")

        for item in data:
            if status == item["status"]:
                print(f"ID: {item["id"]},", f"Description: {item["description"]}")

    except ValueError as e:
        print(e)

def main():
    action, *inputs = arg(sys.argv)
    file = "todo.json"

    match action:
        case "add":
            task = task_object(inputs[0], file)
            add(task, file)
        case "update":
            update(int(inputs[0]), inputs[1], file)
        case "delete":
            delete(int(inputs[0]), file)
        case "mark-in-progress":
            mark_in_progress(int(inputs[0]), file)
        case "mark-done":
            mark_done(int(inputs[0]), file)
        case "list":
            list_tasks(inputs[0], file)
        case _:
            print("Unknown action.")


if __name__ == "__main__":
    main()

