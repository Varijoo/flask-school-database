# Flask School Database Web App

A lightweight Python web application built with Flask and SQLite that serves student records from a database through a clean multi-page HTML interface. Demonstrates full-stack Python web development fundamentals.

## What It Does
- Serves a homepage, an about page, and a data table page
- Connects to a local SQLite database (`School.db`) at runtime
- Queries the `students` table and renders results in an HTML template
- Fully working with Flask's development server

## Tech Stack
`Python` · `Flask` · `SQLite3` · `HTML (Jinja2 templates)` · `pathlib`

## Project Structure
```
flask-school-database/
├── App.py                    # Flask application — routes and DB connection
├── School.db                 # SQLite database with student records
├── build_db_fillin.py        # Script to create and seed the database
├── students_1.csv            # Source data for seeding
└── templates/
    ├── index_fillin.html     # Homepage template
    ├── about.html            # About page
    └── data_table_fillin.html # Student records table
```

## Routes
| Route | Template | Description |
|-------|----------|-------------|
| `/` | `index_fillin.html` | Homepage |
| `/about` | `about.html` | About page |
| `/data` | `data_table_fillin.html` | Student records from DB |

## How to Run
```bash
pip install flask
python build_db_fillin.py   # Creates and seeds School.db
python App.py               # Starts the dev server at http://127.0.0.1:5000
```

## Skills Demonstrated
- Flask routing with `@app.route`
- SQLite connection via Python's built-in `sqlite3` module
- Jinja2 template rendering with `render_template`
- Passing query results from DB to HTML templates
- `pathlib` for cross-platform file path handling
