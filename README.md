# Quick Note Application

A one-page note application built with Python Flask, SQLite, HTML, CSS, and JavaScript Fetch API.

## Features

- Create and save notes.
- Store notes in an SQLite database.
- View saved notes without reloading the page.
- Display newest notes first.
- Reject empty or whitespace-only notes on the server.
- Keep notes after the Flask server is stopped and restarted.

## Requirements

- Python 3.9 or newer
- pip

## Setup and Run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. (Optional) Create and activate a virtual environment:

   **Windows**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the application:

   ```bash
   python app.py
   ```

6. Open http://127.0.0.1:5000/ in your browser.

The SQLite database file (`notes.db`) and its `notes` table are created automatically when the application starts. The database is stored in the project folder.

## API Endpoints

### `GET /notes`

Returns all notes as JSON, newest first.

### `POST /notes`

Accepts JSON:

```json
{
  "text": "My first note"
}
```

Returns the saved note with HTTP status `201`. Empty or whitespace-only notes are rejected with HTTP status `400`.

## Project Structure

```text
quick-note-application/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Screenshot

After running the application, take a screenshot of the page showing the Quick Note Application and at least one saved note. Add the image to this repository as `screenshot.png`, then replace this section with:

```markdown
![Quick Note Application](screenshot.png)
```

## Author

Vemula Vaishnavi
