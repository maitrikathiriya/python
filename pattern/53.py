for i in range(1, 6):
    for j in range(i,5):
        print("  ", end="")

    for j in range(1, i + 1):
        print("*", end="")

    for j in range(i - 1, 0, -1):
        print("*", end="")

    print("\n")


for i in range(1, 6):
    for j in range(1, i + 1):
        print("  ", end="")

    for j in range(1, 6- i):
        print("*", end="")

    for j in range(4 - i, 0, -1):
        print("*", end="")

    print("\n")
