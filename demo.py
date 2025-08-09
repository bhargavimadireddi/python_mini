x = int(input("Enter value of a: "))
y = int(input("Enter value of b: "))

while True:
    print("\n--- Python Operations Menu ---")
    print("1. Arithmetic Operations")
    print("2. Comparison Operations")
    print("3. Logical Operations")
    print("4. Assignment Operations")
    print("5. Bitwise Operations")
    print("6. Membership Operations")
    print("7. Identity Operations")
    print("8. Exit")

    choice = input("Enter your choice (1-8): ")

    if choice == "1":
        print("\nArithmetic Operations:")
        print("x + y =", x + y)
        print("x - y =", x - y)
        print("x * y =", x * y)
        print("x / y =", x / y)
        print("x // y =", x // y)
        print("x % y =", x % y)
        print("x ** y =", x ** y)

    elif choice == "2":
        print("\nComparison Operations:")
        print("x == y:", x == y)
        print("x != y:", x != y)
        print("x > y:", x > y)
        print("x < y:", x < y)
        print("x >= y:", x >= y)
        print("x <= y:", x <= y)

    elif choice == "3":
        a_bool = bool(x)
        b_bool = bool(y)
        print("\nLogical Operations:")
        print("a_bool and b_bool:", a_bool and b_bool)
        print("a_bool or b_bool:", a_bool or b_bool)
        print("not a_bool:", not a_bool)

    elif choice == "4":
        c = x
        print("\nAssignment Operations:")
        c += y
        print("c after += y:", c)
        c -= y
        print("c after -= y:", c)
        c *= y
        print("c after *= y:", c)
        c /= y
        print("c after /= y:", c)

    elif choice == "5":
        print("\nBitwise Operations:")
        print("x & y =", x & y)
        print("x | y =", x | y)
        print("x ^ y =", x ^ y)
        print("~x =", ~x)
        print("x << 1 =", x << 1)
        print("x >> 1 =", x >> 1)

    elif choice == "6":
        text = "python"
        print("\nMembership Operations:")
        print("'p' in text:", 'p' in text)
        print("'z' not in text:", 'z' not in text)

    elif choice == "7":
        m = [1, 2, 3]
        n = m
        p = [1, 2, 3]
        print("\nIdentity Operations:")
        print("m is n:", m is n)
        print("m is p:", m is p)
        print("m is not p:", m is not p)

    elif choice == "8":
        print("Exiting program. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter a number between 1-8.")