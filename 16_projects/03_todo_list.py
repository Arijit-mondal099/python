import json

FILE_NAME = "todos.json"

def load():
    with open(FILE_NAME, "r") as file:
        try:
            return json.load(file)
        except:
            return { "todos": [] }
        
def save(todos):
    with open(FILE_NAME, "w") as file:
        json.dump(todos, file, indent=4)

def list(todos):
    if not todos:
        print("\nTodos not found :(")
        return
    print()
    for index, todo in enumerate(todos, start=1):
        print(f"{index}. {todo["title"]} - {"Complited :)" if todo["status"] else "Not complited :("}")

def list_com(todos):
    if not todos:
        print("\nTodos not found :(")
        return
    
    com_todos = [todo for todo in todos if todo["status"]]

    if not com_todos:
        print("\nComplited Todos not found :(")
        return
    
    print()
    for index, todo in enumerate(com_todos, start=1):
        print(f"{index}. {todo["title"]}")

def create(data):
    title = input("\nEnter todo title: ").strip()
    if not title:
        print("Todo title is required! :(")
        return
    data["todos"].append({ "title": title, "status": False })
    save(data)

def toggle_complite(data):
    try:
        id = int(input("\nEnter todo ID: "))
    except ValueError:
        print("\nOops todo id must be integer :(")
    
    if id <= 0 or id > len(data["todos"]):
        print(f"\nOops todo not found with ID {id}")
        return
    
    data["todos"][id-1]["status"] = not data["todos"][id-1]["status"]
    save(data)

def delete(data):
    try:
        id = int(input("\nEnter todo ID: "))
    except ValueError:
        print("\nOops todo id must be integer :(")
    
    if id <= 0 or id > len(data["todos"]):
        print(f"\nOops todo not found with ID {id}")
        return
    
    data["todos"].pop(id-1)
    save(data)

def main():
    data = load()
    
    while True:
        print("\n========== Todos ==========")
        print("1. list")
        print("2. list complited")
        print("3. create")
        print("4. toggle complite")
        print("5. delete")
        print("q. exit app")
        print("============================")
        
        choice = input(">> ")
        
        match choice:
            case "1":
                list(data["todos"])
            case "2":
                list_com(data["todos"])
            case "3":
                create(data)
            case "4":
                toggle_complite(data)
            case "5":
                delete(data)
            case "q":
                print("\nBye :)\n")
                break
            case _:
                print("\nOops invalid choice :(")

if __name__ == "__main__":
    main()    
