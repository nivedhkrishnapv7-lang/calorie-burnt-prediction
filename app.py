from flask import Flask, request, jsonify, render_template, redirect, session, flash
import joblib
import numpy as np
import json
import os
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'calorie-burn-prediction-secret-key-2024'

USER_FILE = 'user.json'

def load_users():
    if os.path.exists(USER_FILE):
        with open(USER_FILE, 'r') as f:
            return json.load(f)
    return {"users": {}}

def save_users(data):
    with open(USER_FILE, 'w') as f:
        json.dump(data, f, indent=2)

# Load the model
try:
    model = joblib.load('Calories Burnt Prediction.joblib')
except Exception as e:
    model = None
    print(f"Model load failed: {e}")


def normalize_gender(value):
    if isinstance(value, str):
        value = value.strip().lower()
        if value in ('male', 'm'):
            return 1
        if value in ('female', 'f'):
            return 0
    try:
        iv = int(value)
        return 1 if iv == 1 else 0
    except (TypeError, ValueError):
        return None


@app.route('/')
def home():
    if 'username' in session:
        return redirect('/dashboard')
    return redirect('/login')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        # Validate required fields
        if not username or not password:
            flash('Username and password are required', 'error')
            return redirect('/login')

        users_data = load_users()
        users = users_data.get('users', {})

        if username in users and check_password_hash(users[username]['password'], password):
            session['username'] = username
            return redirect('/dashboard')
        else:
            flash('Login failed. Please check your username and password.', 'error')
            return redirect('/login')

    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        name = request.form.get('name')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        # Validate required fields
        if not username or not name or not password or not confirm_password:
            flash('All fields are required', 'error')
            return redirect('/register')

        if password != confirm_password:
            flash('Passwords do not match', 'error')
            return redirect('/register')

        users_data = load_users()
        users = users_data.get('users', {})

        if username in users:
            flash('Username already exists', 'error')
            return redirect('/register')

        # Hash the password
        hashed_password = generate_password_hash(password)

        # Save user
        users[username] = {
            'name': name,
            'password': hashed_password
        }
        users_data['users'] = users
        save_users(users_data)

        flash('Registration successful! Please login.', 'success')
        return redirect('/login')

    return render_template('register.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect('/login')

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect('/login')
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({'error': 'Model not loaded'}), 500

    data = request.get_json(silent=True)
    if not data:
        return jsonify({'error': 'Invalid JSON payload'}), 400

    try:
        gender = normalize_gender(data.get('gender'))
        age = float(data.get('age'))
        height = float(data.get('height'))
        weight = float(data.get('weight'))
        duration = float(data.get('duration'))
        heart_rate = float(data.get('heart_rate'))
        body_temp = float(data.get('body_temp'))
    except (TypeError, ValueError):
        return jsonify({'error': 'Please provide valid numeric values for all fields'}), 400

    if gender is None:
        return jsonify({'error': 'Gender must be 0/1 or male/female'}), 400

    features = np.array([gender, age, height, weight, duration, heart_rate, body_temp], dtype=float).reshape(1, -1)

    try:
        prediction = model.predict(features)[0]
    except Exception as e:
        return jsonify({'error': f'Prediction failed: {e}'}), 500

    return jsonify({'calories': float(prediction)})

if __name__ == '__main__':
    app.run(debug=True)