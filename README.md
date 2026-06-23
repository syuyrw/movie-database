# Movie Database

A command-line application for managing your personal movie collection. Track movies you've watched, search by title or genre, and rate your favorites—all in a lightweight SQLite database.

## Features

- **Add Movies** – Store movie details including title, genre, release year, watch status, and rating
- **View All Movies** – Display your complete movie collection in a formatted table
- **Search** – Find movies by title or genre with fuzzy matching
- **Update Watch Status** – Mark movies as watched or unwatched
- **Delete Movies** – Remove movies from your collection
- **Dual-Mode Interface** – Interactive menu or command-line arguments

## Requirements

- Python 3.6+
- SQLite3 (included with Python)

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/movie-database.git
cd movie-database
```

## Usage

### Interactive Mode

Run the script with no arguments to start the interactive menu:

```bash
python logic.py
```

You'll see a menu with options to add, view, search, update, or delete movies.

### Command-Line Mode

Run commands directly with arguments:

#### Add a movie
```bash
python logic.py add --name "The Shawshank Redemption" --genre "Drama" --year 1994 --status yes --rating 9.3
```

#### List all movies
```bash
python logic.py list
```

#### Search by movie name
```bash
python logic.py search --name "Inception"
```

#### Search by genre
```bash
python logic.py search --genre "Action"
```

#### Update watch status
```bash
python logic.py status --name "The Matrix" --status yes
```

#### Delete a movie
```bash
python logic.py delete --name "Bad Movie"
```

## Database Schema

The application uses a single `movies` table with the following columns:

| Column | Type    | Description                           |
|--------|---------|---------------------------------------|
| id     | INTEGER | Primary key, auto-increment           |
| name   | TEXT    | Movie title (required)                |
| genre  | TEXT    | Genre classification (required)       |
| year   | TEXT    | Release year (required)               |
| status | TEXT    | Watch status: "yes" or "no"           |
| rating | TEXT    | User rating out of 10                 |

## Project Structure

```
movie-database/
├── README.md
├── logic.py          # Main application file
└── movies.db         # SQLite database (auto-created)
```

## License

This project is open source and available under the MIT License.
