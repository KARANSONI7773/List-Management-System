def update_element(a):
    val = int(input("Enter old value to update: "))
    if val in a:
        new_val = int(input("Enter new value: "))
        idx = a.index(val)
        a[idx] = new_val
        print("✅ Value updated successfully!")
    else:
        print("❌ Value not found!")

    print("Updated List:", a)
