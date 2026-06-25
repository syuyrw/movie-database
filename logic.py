import sqlite3
import argparse
import sys


# insert data
def add_movie(cursor, conn, name=None, genre=None, year=None, status=None, rating=None):
    if not name:
        while True:
            name = input("What is the name of the movie? ")
            if name:
                break
            print("Movie name cannot be empty")
    if not genre:
        while True:
            genre = input("What is the genre of the movie? ")
            if genre:
                break
            print("Genre cannot be empty")
    if not year:
        while True:
            year = input("What year was the movie released? ")
            if year.isdigit() and len(year) == 4:
                year = int(year)
                break
            print("Please enter a valid four digit year")
    if not status:
        while True:
            status = input("Have you watched the movie? (type 'yes', or 'no') ")
            if status in ("yes", "no"):
                break
            print("Status cannot be empty")
    if not rating:
        while True:
            rating = input("What would you rate the movie out of 10? ")
            try:
                rating_val = float(rating)
                if 0 <= rating_val <= 10:
                    rating = rating_val
                    break
            except ValueError:
                pass
            print("Please enter a number between 1 and 10")

    movie_data = (name, genre, year, status, rating)
    cursor.execute(
        "INSERT INTO movies (name, genre, year, status, rating) VALUES (?, ?, ?, ?, ?)",
        movie_data,
    )

    conn.commit()
    print("\nMovie added successfully!\n")

    print_table(cursor)


def print_table(cursor):
    cursor.execute("SELECT * FROM movies")
    all_rows = cursor.fetchall()

    # Print the header row with matching widths
    print(
        f"{'ID':<4} | {'TITLE':<25} | {'GENRE':<15} | {'YEAR':<6} | {'WATCHED':<8} | {'RATING':<6}"
    )
    print("-" * 75)  # Separator line

    # Print each database row using identical padding widths
    for row in all_rows:
        print(
            f"{row[0]:<4} | {row[1]:<25} | {row[2]:<15} | {row[3]:<6} | {row[4]:<8} | {row[5]:<6}"
        )


def search(cursor, name=None, genre=None):

    if not name and not genre:
        movie_genre = input("\nSearch by \n1. Movie name? \n2. Or genre? \n")
        if movie_genre == "1":
            while True:    
                name = input("\nWhat movie are you looking for? ")
                if name:
                    break
                print("Movie name cannot be empty")
            break
        elif movie_genre == "2":
            while True:
                genre = input("\nWhat genre are you looking for? ")
                if genre:
                    break
                print("Genre cannot be empty")
            break
        else:
            print("Please enter 1 or 2")

    if name:
        cursor.execute(f"SELECT * FROM movies WHERE name LIKE ?", (f"%{name}%",))
    elif genre:
        cursor.execute(f"SELECT * FROM movies WHERE genre LIKE ?", (f"%{genre}%",))

    all_rows = cursor.fetchall()

    if not all_rows:
        print("\nNo matching movies found")
        return

    # Print the header row with matching widths
    print(
        f"{'ID':<4} | {'TITLE':<25} | {'GENRE':<15} | {'YEAR':<6} | {'WATCHED':<8} | {'RATING':<6}"
    )
    print("-" * 75)  # Separator line

    # Print each database row using identical padding widths
    for row in all_rows:
        print(
            f"{row[0]:<4} | {row[1]:<25} | {row[2]:<15} | {row[3]:<6} | {row[4]:<8} | {row[5]:<6}"
        )


def status_change(cursor, name=None, status=None, conn=None):
    if not name:
        while True:
            movie_to_edit = input("\nWhat movie do you want to update the status for? ")
            if movie_to_edit:
                break
            print("You must input a movie name")
    else:
        movie_to_edit = name

    movie_param = f"%{movie_to_edit}%"

    cursor.execute(
        f"SELECT id, name, status FROM movies WHERE name LIKE ?", (movie_param,)
    )

    returned_rows = cursor.fetchall()

    if not returned_rows:
        print("No movies found matching that name")
        return

    exact_name = None
    movie_id = None

    if len(returned_rows) > 1 and not name:
        # Interactive mode: prompt user to pick exact match from list
        print()
        for row in returned_rows:
            print(f"{row[1]}")
        while True:
            exact_name = input(
                "Please type the title of the movie you want to edit exactly as it appears in the list above: "
            ).strip()
            if exact_name:
                break
            print("You must enter a movie title")

    elif len(returned_rows) > 1 and name:
        # Programmatic mode: require exact name match to avoid ambiguity
        cursor.execute("SELECT id, name, status FROM movies WHERE name = ?", (name,))

        exact_match = cursor.fetchone()
        if exact_match:
            movie_id = exact_match[0]
        else:
            print(f"Error: Multiple movies matched '{name}'. Please be more specific")
            return
    else:
        movie_id, exact_name, _ = returned_rows[0]

    if not status:
        while True:
            update_choice = input("Have you watched this movie? (type 'yes' or 'no')")
            if update_choice:
                break
            print("Please type yes or no")
        new_status = "yes" if update_choice.lower() in ["yes", "y"] else "no"
    else:
        new_status = "yes" if status.lower() in ["yes", "y"] else "no"

    if movie_id:
        cursor.execute(
            "UPDATE movies SET status = ? WHERE id = ?", (new_status, movie_id)
        )
    else:
        cursor.execute(
            "UPDATE movies SET status = ? WHERE name = ?", (new_status, exact_name)
        )

    if conn:
        conn.commit()
    print(f"Successfully updated status to '{new_status}'!")


def delete_movie(cursor, name=None, conn=None):
    if not name:
        print_table(cursor)
        while True:
            select_delete = input("Type the name of the movie to delete: ")
            if select_delete:
                break
            print("Please type the name of a movie")
    else:
        select_delete = name

    cursor.execute(f"DELETE FROM movies WHERE name = ?", (select_delete,))

    if conn:
        conn.commit()
    print("Movie deleted!")


def main():
    # Connect to database, or create if does not exist
    conn = sqlite3.connect("movies.db")

    cursor = conn.cursor()

    # Create new table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            genre TEXT NOT NULL,
            year TEXT NOT NULL,
            status TEXT NOT NULL,
            rating TEXT NOT NULL
        )
    """)

    if len(sys.argv) == 1:
        # Interactive mode: no CLI arguments, show menu loop
        while True:
            print("\nWelcome to the movie database!")
            selection = input(
                "\nWhat would you like to do? \n1. Add new movie \n2. View list of movies\n3. Search\n4. Update watch status\n5. Delete movie\nType number of selection: "
            )

            if selection == "1":
                add_movie(cursor, conn)
            elif selection == "2":
                print_table(cursor)
            elif selection == "3":
                search(cursor)
            elif selection == "4":
                status_change(cursor, conn=conn)
            elif selection == "5":
                delete_movie(cursor, conn=conn)

            elif selection == "0":
                print("\nBye")
                return

            else:
                print("Please type one of the listed numbers!")

    # CLI mode: parse command-line arguments
    parser = argparse.ArgumentParser(description="Movie Management CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Wire add subcommand
    add_parser = subparsers.add_parser("add", help="Add a new movie")
    add_parser.add_argument("--name", nargs="?", default=None)
    add_parser.add_argument("--genre", nargs="?", default=None)
    add_parser.add_argument("--year", nargs="?", default=None)
    add_parser.add_argument("--status", nargs="?", default=None)
    add_parser.add_argument("--rating", nargs="?", default=None)
    add_parser.set_defaults(func=add_movie)

    # Wire list subcommand
    list_parser = subparsers.add_parser("list", help="View all movies in database")
    list_parser.set_defaults(func=print_table)

    # Wire search subcommand

    search_parser = subparsers.add_parser(
        "search", help="Search by movie name or genre"
    )
    group = search_parser.add_mutually_exclusive_group(required=True)

    group.add_argument("--name", nargs="?", default=None)
    group.add_argument("--genre", nargs="?", default=None)
    search_parser.set_defaults(func=search)

    # Wire status update subcommand
    status_parser = subparsers.add_parser("status", help="Update watch status")
    status_parser.add_argument("--name", default=None, help="Name of the movie")
    status_parser.add_argument(
        "--status",
        default=None,
        choices=["yes", "y", "no", "n"],
        help="Set status to yes or no",
    )
    status_parser.set_defaults(func=status_change)

    # Wire delete subcommand
    delete_parser = subparsers.add_parser("delete", help="Delete movie by title")
    delete_parser.add_argument("--name", default=None, help="Name of the movie")
    delete_parser.set_defaults(func=delete_movie)

    args = parser.parse_args()
    args_dict = vars(args)

    func_to_call = args_dict.pop("func")
    args_dict.pop("command")

    if func_to_call == add_movie:
        func_to_call(cursor=cursor, conn=conn, **args_dict)
    elif func_to_call == print_table:
        func_to_call(cursor=cursor)
    elif func_to_call == search:
        func_to_call(cursor=cursor, **args_dict)
    elif func_to_call == status_change:
        func_to_call(cursor=cursor, **args_dict, conn=conn)
    elif func_to_call == delete_movie:
        func_to_call(cursor=cursor, **args_dict, conn=conn)

    conn.close()


if __name__ == "__main__":
    main()
