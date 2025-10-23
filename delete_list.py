def delete_operations(a):
    print("\n1 → Remove by value")
    print("2 → Pop by index")
    print("3 → Delete by index")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        val = int(input("Enter value to remove: "))
        if val in a:
            a.remove(val)
        else:
            print("❌ Value not found!")
    elif choice == 2:
        idx = int(input("Enter index to pop: "))
        if 0 <= idx < len(a):
            a.pop(idx)
        else:
            print("❌ Invalid index!")
    elif choice == 3:
        idx = int(input("Enter index to delete: "))
        if 0 <= idx < len(a):
            del a[idx]
        else:
            print("❌ Invalid index!")
    else:
        print("❌ Invalid choice!")

    print("✅ Updated List:", a)
