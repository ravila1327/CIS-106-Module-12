def display_players(names, averages):
    for i in range(10):
        print(names[i], averages[i])


def search_player(names, averages, search_name):
    found = False

    for i in range(10):
        if names[i] == search_name:
            print("Player:", names[i])
            print("Batting Average:", averages[i])
            found = True

    if found == False:
        print("Name not found")


def main():
    names = ["Smith", "Johnson", "Williams", "Brown", "Jones",
             "Garcia", "Miller", "Davis", "Wilson", "Taylor"]

    averages = [.285, .310, .275, .295, .325,
                .260, .300, .290, .315, .280]

    print("Player Names and Batting Averages:")
    display_players(names, averages)

    search_name = ""

    while search_name != "quit":
        search_name = input("Enter last name to search or quit: ")

        if search_name != "quit":
            search_player(names, averages, search_name)


main()

