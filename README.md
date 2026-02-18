# Project BSCIT

This workspace contains several static pages and a small Flask backend for handling login/registration.

## Running the Flask service

You don’t need to change directories manually – there are two helper scripts at the project root:

- **PowerShell**: `.
run_backend.ps1`
- **Command Prompt**: `run_backend.bat`

Each script switches into the `backend` folder and executes `python app.py`.

When the server starts you will see:

```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

Visit `http://127.0.0.1:5000/` in your browser to load the login/register form.

### Creating a virtual environment (optional)

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1   # PowerShell
pip install -r requirements.txt
```

You can run the same commands from the root folder by prefixing `cd backend`.

## Troubleshooting login/register

1. **Access via HTTP** – make sure you open the page served by Flask (`http://127.0.0.1:5000/`).
   Opening `index2.html` directly with `file://` will block the fetch calls and nothing will work.
2. **Use Developer Tools (F12)**
   - Network tab shows request URLs, payloads, and response codes.
   - Console tab shows any JavaScript errors.
3. **Check the Flask log** in the terminal where the server is running. It now prints debug lines such as `Register payload:` and notes if required fields are missing.
   - A `400` response means either malformed JSON or missing email/password.
   - The server’s log entry for `Login missing fields:` helps you spot wrong input.
4. **Refresh/clear cache** after editing `index2.js`; previous versions contained incorrect validation logic that could block submissions.
5. **Reset database** by deleting `backend/users.db` if you want to start over.

With these steps you can figure out why a registration or login didn’t succeed.

> **Tip:** the login page’s JS is referenced as `index2.js?v=2` to avoid browser cache. When you edit `index2.js`, hard–refresh the page (Ctrl+F5) or increment the `v=` number so the browser loads the new version.  

## Notes

- `backend/static` holds copies of the HTML pages (home, about, buy, rental, pg) along with CSS, JS and the `image` folder. These are what the Flask server serves when you browse the site.
- If you edit the versions in the workspace root you’ll need to copy them into `backend/static` again or restart the server to see changes.
- The Flask API endpoints are:
  - `POST /register` – expects JSON with `email`, `password`, `full_name`, `favourite_song`, `milk_before_cereal`.
  - `POST /login` – expects JSON with `email` and `password`.

Enjoy building on top of this simple backend!
