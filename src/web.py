import sys
import os
sys.path.insert(0, '/home/adjie/.local/lib/python3.10/site-packages')
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from flask import Flask, render_template, request, redirect, url_for, session, flash
from src.db import DatabaseManager

app = Flask(__name__, template_folder='../templates')
app.secret_key = 'dev-secret-key'  # Change in production
db = DatabaseManager()

@app.before_request
def check_pin():
    stored_pin = db.get_setting('parent_pin')
    if stored_pin is None:
        # Allow wizard for initial setup
        if request.endpoint not in ['wizard', 'login', 'static']:
            return redirect(url_for('wizard'))
    else:
        # Require PIN for all other routes
        if request.endpoint not in ['login', 'static'] and 'pin' not in session:
            return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        pin = request.form.get('pin')
        stored_pin = db.get_setting('parent_pin')
        if stored_pin and pin == stored_pin:
            session['pin'] = True
            return redirect(url_for('home'))
        flash('Invalid PIN')
    return render_template('login.html')

@app.route('/')
def home():
    # Dummy data for MVP
    sessions_count = 5  # Placeholder
    return render_template('home.html', sessions_count=sessions_count)

@app.route('/wizard', methods=['GET', 'POST'])
def wizard():
    if request.method == 'POST':
        language = request.form.get('language')
        accent = request.form.get('accent')
        session_length = request.form.get('session_length')
        wake_phrase = request.form.get('wake_phrase')
        pin = request.form.get('pin')
        
        db.save_setting('language', language)
        db.save_setting('accent', accent)
        db.save_setting('session_length', session_length)
        db.save_setting('wake_phrase', wake_phrase)
        db.save_setting('parent_pin', pin)
        
        flash('Setup complete!')
        return redirect(url_for('home'))
    return render_template('wizard.html')

@app.route('/settings', methods=['GET', 'POST'])
def settings():
    if request.method == 'POST':
        language = request.form.get('language')
        accent = request.form.get('accent')
        session_length = request.form.get('session_length')
        wake_phrase = request.form.get('wake_phrase')
        
        db.save_setting('language', language)
        db.save_setting('accent', accent)
        db.save_setting('session_length', session_length)
        db.save_setting('wake_phrase', wake_phrase)
        
        flash('Settings updated!')
    # Load current settings
    settings_data = {
        'language': db.get_setting('language') or 'English',
        'accent': db.get_setting('accent') or 'US',
        'session_length': db.get_setting('session_length') or '5',
        'wake_phrase': db.get_setting('wake_phrase') or "OK buddy, let's start"
    }
    return render_template('settings.html', settings=settings_data)

@app.route('/progress')
def progress():
    # Dummy progress data
    total_sessions = 10
    total_minutes = 50
    challenges = ['th sound', 'ending consonants']
    return render_template('progress.html', total_sessions=total_sessions, total_minutes=total_minutes, challenges=challenges)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)