def search_element(a):
    val = int(input("Enter value to search: "))
    if val in a:
        print(f"✅ {val} found at index {a.index(val)}")
    else:
        print("❌ Value not found!")
