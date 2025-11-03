import os
from datetime import timedelta
from flask import Flask, render_template, request, redirect, url_for, session, flash
from pymongo import MongoClient
from dotenv import load_dotenv
import bcrypt
from flask_talisman import Talisman
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

load_dotenv()

app = Flask(__name__, static_folder='static', template_folder='templates')
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'dev-secret-change-this')
app.permanent_session_lifetime = timedelta(hours=1)

CSP = {
    'default-src': ["'self'"],
    'script-src': ["'self'", "https://cdn.jsdelivr.net"],
    'style-src': ["'self'", "https://cdn.jsdelivr.net", "'unsafe-inline'"],
    'img-src': ["'self'", "data:"]
}

Talisman(app, content_security_policy=CSP, force_https=False)

if os.getenv('FLASK_ENV') == 'production':
    limiter = Limiter(app, key_func=get_remote_address, default_limits=["200 per day", "50 per hour"])
else:
    limiter = Limiter(app, key_func=get_remote_address, default_limits=[])

MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/flask_login')
client = MongoClient(MONGO_URI)
try:
    db = client.get_default_database() if client.get_default_database() else client['flask_login']
except Exception:
    db = client['flask_login']

users_col = db['users']

def hash_password(password: str) -> str:
    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    return hashed.decode('utf-8')  # store as utf-8 string

def check_password(password: str, hashed: str) -> bool:
    try:
        return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
    except Exception:
        return False

# Routes
@app.route('/')
def index():
    user = session.get('user')
    return render_template('index.html', user=user)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username','').strip()
        password = request.form.get('password','')
        if not username or len(username) < 3 or not password or len(password) < 6:
            flash('Invalid input: username >=3 chars, password >=6 chars', 'danger')
            return redirect(url_for('register'))
        if users_col.find_one({'username': username}):
            flash('Username already exists', 'warning')
            return redirect(url_for('register'))
        pw_hash = hash_password(password)
        users_col.insert_one({'username': username, 'password': pw_hash})
        flash('Registration successful. Please login.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username','').strip()
        password = request.form.get('password','')
        user = users_col.find_one({'username': username})
        if not user or not check_password(password, user['password']):
            flash('Invalid credentials', 'danger')
            return redirect(url_for('login'))
        session.permanent = True
        session['user'] = {'username': username, '_id': str(user.get('_id'))}
        flash('Logged in successfully', 'success')
        return redirect(url_for('dashboard'))
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    user = session.get('user')
    if not user:
        flash('Please login first', 'warning')
        return redirect(url_for('login'))
    return render_template('dashboard.html', user=user)

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out', 'info')
    return redirect(url_for('index'))

@app.route('/health')
def health():
    return {'status': 'ok'}, 200

if __name__ == '__main__':
    host = os.getenv('HOST', '127.0.0.1')
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_ENV', 'production') != 'production'
    app.run(host=host, port=port, debug=debug)
