def display_names(last_names, scores):
    for i in range(10):
        print(last_names[i], scores[i])


def display_reverse(last_names, scores):
    i = 9
    while i >= 0:
        print(last_names[i], scores[i])
        i = i - 1


def main():
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones",
                  "Garcia", "Miller", "Davis", "Wilson", "Taylor"]

    scores = [85, 92, 78, 88, 95, 73, 90, 82, 87, 91]

    print("Names and Scores:")
    display_names(last_names, scores)

    print("\nNames and Scores in Reverse Order:")
    display_reverse(last_names, scores)


main()

