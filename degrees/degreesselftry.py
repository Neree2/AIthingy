import csv
import sys

# Add the directory containing 'degrees' to the Python path
sys.path.append('c:/Users/ASUS/OneDrive/เดสก์ท็อป/Aithingy/degrees')

# Import the required modules
from util import Node, StackFrontier, QueueFrontier



# create a variable thingy
# Maps names to a set of corresponding person_ids
names = {}
# Maps person_ids to a dictionary of: name, birth, movies (a set of movie_ids)
people = {}
# Maps movie_ids to a dictionary of: title, year, stars (a set of person_ids)
movies = {}

# the variable that load_data function get in is directory type
def load_data(directory):
    """
    Load data from CSV files into memory.
    """
    # Load people
    # with statement is used in exception handling to make the code cleaner and much more readable.
    # encoding="utf-8" to translate any Unicode character to a matching 
    # unique binary string, and can also translate the binary string back to a Unicode character
    # encoding to to ensure the integrity and usability of data
    directory = 'c:/Users/ASUS/OneDrive/เดสก์ท็อป/Aithingy/degrees/large'

    with open(f"{directory}/people.csv", encoding="utf-8") as f:
        # variable reader is right now maps the read information into a dictionary (f)
        reader = csv.DictReader(f)
        for row in reader:
            people[row["id"]] = {
                # "name": row["name"], just like the row["id"] which is also header 
                # like the header int his is id name birth
                # row["id"]==row["title"] and row["year"]
                "name": row["name"],
                "birth": row["birth"],
                # "movies": set() empty row
                "movies": set()
                # set() The items in a set list are unordered, so it will appear in random order
            }
            # .lower() converts all uppercase characters in a string into lowercase characters and returns it
            if row["name"].lower() not in names:
                names[row["name"].lower()] = {row["id"]}
            else:
                names[row["name"].lower()].add(row["id"])

    # Load movies
    with open(f"{directory}/movies.csv", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            movies[row["id"]] = {
                "title": row["title"],
                "year": row["year"],
                "stars": set()
            }

    # Load stars
    with open(f"{directory}/stars.csv", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                people[row["person_id"]]["movies"].add(row["movie_id"])
                movies[row["movie_id"]]["stars"].add(row["person_id"])
            except KeyError:
                pass


def main():
    if len(sys.argv) > 2:
        sys.exit("Usage: python degrees.py [directory]")
    directory = sys.argv[1] if len(sys.argv) == 2 else "large"

    # Load data from files into memory
    print("Loading data...")
    load_data(directory)
    print("Data loaded.")

    # find that two person we wanna get the degrees
    source = person_id_for_name(input("Name: "))
    if source is None:
        sys.exit("Person not found.")
    # Keep prompting for the second person until a valid name is entered
    while True:
        target = person_id_for_name(input("Name: "))
        if target is None:
            print("Person not found. Please enter a valid name.")
        else:
            break
    # use def shortest_path to find the first(source) and last(target) person degrees
    path = shortest_path(source, target)

    # this is the return output part
    if path is None:
        print("Not connected.")
    else:
        degrees = len(path)
        print(f"{degrees} degrees of separation.")
        path = [(None, source)] + path
        for i in range(degrees):
            person1 = people[path[i][1]]["name"]
            person2 = people[path[i + 1][1]]["name"]
            movie = movies[path[i + 1][0]]["title"]
            print(f"{i + 1}: {person1} and {person2} starred in {movie}")

# the work
def shortest_path(source, target):
    """
    Returns the shortest list of (movie_id, person_id) pairs
    that connect the source to the target.

    If no possible path, returns None.
    """

    # TODO
    raise NotImplementedError


def person_id_for_name(name):
    """
    Returns the IMDB id for a person's name,
    resolving ambiguities as needed.
    """

    # .get() returns the value of the item with the specified key.
    # dictionary.get(keyname, value)
    person_ids = list(names.get(name.lower(), set()))
    if len(person_ids) == 0:
        return None
    elif len(person_ids) > 1:
        print(f"Which '{name}'?")
        for person_id in person_ids:
            person = people[person_id]
            name = person["name"]
            birth = person["birth"]
            print(f"ID: {person_id}, Name: {name}, Birth: {birth}")
        try:
            person_id = input("Intended Person ID: ")
            if person_id in person_ids:
                return person_id
        except ValueError:
            pass
        return None
    else:
        return person_ids[0]


def neighbors_for_person(person_id):
    """
    Returns (movie_id, person_id) pairs for people
    who starred with a given person.
    """
    movie_ids = people[person_id]["movies"]
    neighbors = set()
    for movie_id in movie_ids:
        for person_id in movies[movie_id]["stars"]:
            neighbors.add((movie_id, person_id))
    return neighbors


if __name__ == "__main__":
    main()

