def display_names(last_names, scores):
    for i in range(10):
        print(last_names[i], scores[i])


def find_high_low(last_names, scores):
    high_var = 0
    high_index = 0

    low_var = 999
    low_index = 0

    for i in range(10):
        if scores[i] > high_var:
            high_var = scores[i]
            high_index = i

        if scores[i] < low_var:
            low_var = scores[i]
            low_index = i

    print("Highest Score:", last_names[high_index], high_var)
    print("Lowest Score:", last_names[low_index], low_var)


def main():
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones",
                  "Garcia", "Miller", "Davis", "Wilson", "Taylor"]

    scores = [85, 92, 78, 88, 95, 73, 90, 82, 87, 91]

    print("Names and Scores:")
    display_names(last_names, scores)

    print()
    find_high_low(last_names, scores)


main()

