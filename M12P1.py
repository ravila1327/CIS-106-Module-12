def display_names(names):
    for i in range(10):
        print(names[i])


def display_reverse(names):
    i = 9
    while i >= 0:
        print(names[i])
        i = i - 1


def main():
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones",
                  "Garcia", "Miller", "Davis", "Wilson", "Taylor"]

    print("Names:")
    display_names(last_names)

    print("Names in reverse order:")
    display_reverse(last_names)


main()
