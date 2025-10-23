def add_operations(a):
    print("\n1 → Append element")
    print("2 → Insert element")
    print("3 → Extend list")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        val = int(input("Enter number to append: "))
        a.append(val)
    elif choice == 2:
        val = int(input("Enter number to insert: "))
        pos = int(input("Enter position: "))
        a.insert(pos, val)
    elif choice == 3:
        vals = list(map(int, input("Enter numbers separated by space: ").split()))
        a.extend(vals)
    else:
        print("❌ Invalid choice!")

    print("✅ Updated List:", a)
