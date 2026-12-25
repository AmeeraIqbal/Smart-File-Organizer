# Smart File Organizer

A command-line tool that sorts the files in a folder into subfolders by file type, based on their extensions.

## Features

- Sorts files into `Images`, `Documents`, `Videos`, `Audio`, `Archives`, and `Code` folders.
- Moves unsupported file types into an `Others` folder.
- Never overwrites a file. If a file with the same name already exists in the destination, the new file is skipped.
- Skips subfolders and symbolic links.
- Dry-run mode shows what would move without changing anything.
- Writes an activity log to `organizer.log`, saved next to `main.py`.

## Requirements

- Python 3.9 or later
- No external libraries

## Getting Started

Clone the repository and open the project folder:

```
git clone https://github.com/AmeeraIqbal/Smart-File-Organizer.git
cd Smart-File-Organizer
```

## Usage

Preview the changes without moving any files:

```
python main.py "PATH_TO_YOUR_FOLDER" --dry-run
```

Organize the folder:

```
python main.py "PATH_TO_YOUR_FOLDER"
```

Show the supported file categories:

```
python main.py --categories
```

Show all options:

```
python main.py --help
```

Use quotes around the path if it contains spaces. Run a dry run first to check the results before organizing a folder you care about.

## Running Tests

```
python -m unittest -v
```

The tests cover file categorization, file movement, dry-run mode, duplicate protection, and invalid folder paths.

## Project Structure

```
Smart-File-Organizer/
├── main.py
├── test_organizer.py
├── README.md
└── .gitignore
```

## Author

GitHub: [@AmeeraIqbal](https://github.com/AmeeraIqbal)

## License

This project is for educational and learning purposes.
