// front-end logic for interacting with Flask backend

// ensure we're being served over HTTP
if (window.location.protocol === 'file:') {
    alert('Login page must be opened via the Flask server (http://127.0.0.1:5000/)');
}

// grab elements once
const emailEl = document.getElementById('email');
const passwordEl = document.getElementById('password');
const fullNameEl = document.getElementById('full_name');
const favSongEl = document.getElementById('favourite_song');
const milkBeforeEl = document.getElementById('milk_before_cereal');

// helper validators
function validate_email(email) {
    const expression = /^[^@]+@\w+(\.\w+)+\w$/;
    return expression.test(email);
}
function validate_password(password) {
    return password && password.length >= 6;
}
function validate_field(field) {
    return field && field.length > 0;
}

async function register() {
    const email = emailEl.value.trim();
    const password = passwordEl.value;
    const full_name = fullNameEl.value.trim();
    const favourite_song = favSongEl.value.trim();
    const milk_before_cereal = milkBeforeEl.value.trim();

    if (!validate_email(email) || !validate_password(password)) {
        alert('Email or password is invalid');
        return;
    }
    if (!validate_field(full_name) || !validate_field(favourite_song) || !validate_field(milk_before_cereal)) {
        alert('Please fill in all fields');
        return;
    }

    try {
        const res = await fetch('/register', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password, full_name, favourite_song, milk_before_cereal })
        });
        const data = await res.json();
        console.log('register response', res.ok, data);
        if (res.ok) {
            // redirect without waiting for alert
            window.location.replace('/static/homepage.html');
        } else {
            console.warn('registration failed', data);
            alert(data.message || 'Registration failed');
        }
    } catch (err) {
        console.error(err);
        alert('Network error');
    }
}

async function login() {
    const email = emailEl.value.trim();
    const password = passwordEl.value;

    if (!validate_email(email) || !validate_password(password)) {
        alert('Email or password is invalid');
        return;
    }

    try {
        const res = await fetch('/login', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password })
        });
        const data = await res.json();
        console.log('login returned', res.ok, data);
        console.log('login response', res.ok, data);
        if (res.ok) {
            // go directly to homepage without alerting
            window.location.replace('/static/homepage.html');
        } else {
            console.warn('login failed', data);
            alert(data.message || 'Login failed');
        }
    } catch (err) {
        console.error(err);
        alert('Network error');
    }
}

// expose functions globally for inline onclick attributes
window.register = register;
window.login = login;