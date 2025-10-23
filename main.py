import mylist
import add_list
import delete_list
import update_list
import search_list

print("🔥 Welcome to List Management System 🔥")
a = mylist.lst()

while True:
    print("\n========== MENU ==========")
    print("1 → Show List")
    print("2 → Add Element")
    print("3 → Delete Element")
    print("4 → Update Element")
    print("5 → Search Element")
    print("6 → Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("📋 Current List:", a)
    elif choice == 2:
        add_list.add_operations(a)
    elif choice == 3:
        delete_list.delete_operations(a)
    elif choice == 4:
        update_list.update_element(a)
    elif choice == 5:
        search_list.search_element(a)
    elif choice == 6:
        print("👋 Goodbye!")
        break
    else:
        print("❌ Invalid choice! Try again.")
