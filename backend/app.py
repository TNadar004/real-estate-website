from flask import Flask, request, jsonify, g, redirect
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

DATABASE = 'users.db'

app = Flask(__name__)
app.config['DATABASE'] = DATABASE


def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(app.config['DATABASE'])
        db.row_factory = sqlite3.Row
    return db


def init_db():
    with app.app_context():
        db = get_db()
        cursor = db.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                full_name TEXT,
                favourite_song TEXT,
                milk_before_cereal TEXT,
                last_login TEXT
            )
        ''')
        db.commit()


@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()


@app.route('/register', methods=['POST'])
def register():
    # log received JSON for debugging
    try:
        data = request.get_json(force=True)
    except Exception as e:
        app.logger.debug('Invalid JSON payload: %s', e)
        return jsonify({'success': False, 'message': 'Invalid JSON'}), 400

    app.logger.debug('Register payload: %s', data)
    email = data.get('email')
    password = data.get('password')
    full_name = data.get('full_name')
    favourite_song = data.get('favourite_song')
    milk_before_cereal = data.get('milk_before_cereal')

    if not email or not password:
        app.logger.debug('Missing email or password: %s %s', email, password)
        return jsonify({'success': False, 'message': 'Email and password are required'}), 400

    db = get_db()
    cursor = db.cursor()
    try:
        pwd_hash = generate_password_hash(password)
        cursor.execute(
            'INSERT INTO users (email, password_hash, full_name, favourite_song, milk_before_cereal, last_login)'
            ' VALUES (?, ?, ?, ?, ?, ?)',
            (email, pwd_hash, full_name, favourite_song, milk_before_cereal, datetime.utcnow().isoformat())
        )
        db.commit()
        # if client expects JSON, send JSON; otherwise redirect to home page
        if request.accept_mimetypes.accept_json:
            return jsonify({'success': True, 'message': 'User registered'})
        else:
            return redirect('/static/homepage.html')
    except sqlite3.IntegrityError:
        if request.accept_mimetypes.accept_json:
            return jsonify({'success': False, 'message': 'Email already registered'}), 409
        else:
            return redirect('/static/index2.html')


@app.route('/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        app.logger.debug('Login missing fields: %s %s', email, password)
        return jsonify({'success': False, 'message': 'Email and password are required'}), 400

    db = get_db()
    cursor = db.cursor()
    cursor.execute('SELECT * FROM users WHERE email = ?', (email,))
    user = cursor.fetchone()
    if user and check_password_hash(user['password_hash'], password):
        cursor.execute(
            'UPDATE users SET last_login = ? WHERE id = ?',
            (datetime.utcnow().isoformat(), user['id'])
        )
        db.commit()
        if request.accept_mimetypes.accept_json:
            return jsonify({'success': True, 'message': 'Login successful'})
        else:
            return redirect('/static/homepage.html')
    else:
        if request.accept_mimetypes.accept_json:
            return jsonify({'success': False, 'message': 'Invalid email or password'}), 401
        else:
            return redirect('/static/index2.html')


# static files served from parent directory
@app.route('/')
def index():
    return redirect('/static/homepage.html')

@app.route('/login')
def login_page():
    return app.send_static_file('index2.html')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
