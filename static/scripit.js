const form = document.getElementById('prediction-form');
const resultBox = document.getElementById('result');
const resultValue = document.getElementById('calorie-value');

if (form && resultBox && resultValue) {
    form.addEventListener('submit', async function (e) {
        e.preventDefault();

        const data = {
            gender: parseInt(document.getElementById('gender').value, 10),
            age: parseFloat(document.getElementById('age').value),
            height: parseFloat(document.getElementById('height').value),
            weight: parseFloat(document.getElementById('weight').value),
            duration: parseFloat(document.getElementById('duration').value),
            heart_rate: parseFloat(document.getElementById('heart_rate').value),
            body_temp: parseFloat(document.getElementById('body_temp').value)
        };

        console.log("Data ready for ML Model:", data);

        if (Object.values(data).some(value => Number.isNaN(value))) {
            resultBox.classList.remove('hidden');
            resultValue.innerText = 'Please fill out all fields correctly.';
            return;
        }

        resultBox.classList.remove('hidden');
        resultValue.innerText = 'Calculating...';

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.error || `${response.status} ${response.statusText}`);
            }

            if (typeof result.calories !== 'number' || Number.isNaN(result.calories)) {
                throw new Error(result.error || 'Invalid prediction response');
            }

            resultValue.innerText = `${result.calories.toFixed(1)} kcal`;
        } catch (error) {
            console.error('Prediction error:', error);
            resultValue.innerText = `Error: ${error.message}`;
        }
    });
}

console.log('Script loaded');

// Login form handler
const loginForm = document.getElementById('login-form');
if (loginForm) {
    // Check for error messages and add shake effect
    const errorMessages = document.querySelectorAll('.flash-message.error');
    if (errorMessages.length > 0) {
        loginForm.classList.add('shake');
        // Remove shake class after animation
        setTimeout(() => {
            loginForm.classList.remove('shake');
        }, 500);
    }

    loginForm.addEventListener('submit', function (e) {
        // Let the form submit normally to the server
        // No preventDefault needed since server handles authentication
    });
}

// Register form handler
const registerForm = document.getElementById('register-form');
if (registerForm) {
    // Check for error messages and add shake effect
    const errorMessages = document.querySelectorAll('.flash-message.error');
    if (errorMessages.length > 0) {
        registerForm.classList.add('shake');
        // Remove shake class after animation
        setTimeout(() => {
            registerForm.classList.remove('shake');
        }, 500);
    }

    registerForm.addEventListener('submit', function (e) {
        const password = document.getElementById('password').value;
        const confirmPassword = document.getElementById('confirm_password').value;
        if (password !== confirmPassword) {
            e.preventDefault();
            alert('Passwords do not match.');
            return;
        }
        // Let the form submit normally to the server
    });
}