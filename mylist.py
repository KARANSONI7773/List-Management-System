def lst():
    n = int(input("How many elements do you want in the list? "))
    a = []
    for i in range(n):
        val = int(input(f"Enter element {i+1}: "))
        a.append(val)
    return a
