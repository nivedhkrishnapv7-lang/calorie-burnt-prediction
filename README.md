# Calorie Burnt Prediction

A Flask web application that predicts calories burned during exercise using a trained machine learning model.

## 🚀 Project Overview

This project allows users to register, log in, and estimate calories burned based on exercise and body measurements. The app uses a pre-trained model stored in `Calories Burnt Prediction.joblib` and presents results through a responsive HTML interface.

## ✨ Features

- User registration and login
- Secure password storage and session management
- Calories burned prediction using a machine learning model
- Responsive web interface with modern styles and JavaScript form handling
- Local user data stored in `user.json`

## 🧰 Installation

1. Clone or download this repository.
2. Create a Python virtual environment (recommended):
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## ▶️ Running the App

1. Start the Flask application:
   ```bash
   python app.py
   ```
2. Open a browser and visit:
   ```text
   http://127.0.0.1:5000
   ```

## 📝 Usage

1. Register a new account on the registration page.
2. Log in using your username and password.
3. Enter your personal and exercise details:
   - Gender
   - Age
   - Height
   - Weight
   - Exercise duration
   - Heart rate
   - Body temperature
4. Submit the form to see the predicted calories burned.
5. Use the logout button to end your session.

## 📁 Project Structure

- `app.py` — Main Flask application and routing logic
- `Calories Burnt Prediction.joblib` — Trained machine learning model used for predictions
- `calories.csv`, `exercise.csv` — Original dataset files
- `user.json` — Local storage for registered users
- `templates/` — HTML templates for index, login, and registration pages
- `static/` — CSS and JavaScript assets
  - `static/style.css`
  - `static/script.js`
  - `static/scripit.js`

## 🧪 Testing

Run the test file to verify prediction endpoints or application logic if tests are provided:
```bash
python test_predict.py
```

## 💡 Notes

- Make sure the model file `Calories Burnt Prediction.joblib` is present in the project root.
- The application uses local JSON storage for user accounts; do not use this setup for production without a proper database and security review.

## 📌 License

This project is provided as-is for learning and demonstration purposes.
