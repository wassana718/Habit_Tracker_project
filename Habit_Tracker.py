# create a habits dictionary
habits = {}

# habit add function()
def add_habit():
    name = input("Enter habit name: ")
    habits[name] = False
    print("Habit added!")

# complete habit function
def complete_habit():
    name = input("Enter habit name to mark complete: ")
    if name in habits:
        habits[name] = True
        print("Habit marked aas completed!")
    else:
        print("Habit not found.")

# view habit function()
def view_habits():
    if not habits:
        print("No habits added yet.")
        return
    
    print("Your Habits:")
    for habit, status in habits.items():
        if status:
            print(f"{habit} : completed")

        else:
            print(f"{habit} : Not completed")

while True:
    print("\n--- Habit Tracker ---")
    print("1. Add Habit")
    print("2. Complete Habit")
    print("3. View Habits")
    print("4. Exit")

# input user 
    choice = input("Choose option: ")

    if choice == "1":
        add_habit()
    elif choice == "2":
        complete_habit()
    elif choice == "3":
        view_habits()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")