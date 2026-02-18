# Flask Backend for Login Form

This folder contains a simple Flask application that replaces the original Firebase-based backend.

## Features

- POST `/register` accepts JSON payload and creates a user in a local SQLite database.
- POST `/login` checks credentials and updates last login timestamp.
- Static files (`index2.html`, `index2.css`, `index2.js`) are served from the `static` folder.

## Getting started

1. **Create a virtual environment** (recommended):
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1  # PowerShell
   ```

2. **Install dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```powershell
   python app.py
   ```

   The server will listen on http://127.0.0.1:5000/

4. **Open your browser** and navigate to the root URL. The login/register form should appear.

## Notes

- The SQLite database file `users.db` will be created automatically in the backend directory.
- Passwords are hashed using Werkzeug's `generate_password_hash`.
- You can reset the database by deleting `users.db` and restarting the app.

Feel free to extend the backend (e.g. add sessions, templates, or use a different database).
