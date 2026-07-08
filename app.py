from flask import Flask, render_template_string, request, redirect, url_for, session
import os
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = "premium-login-secret-key-2024"

USERS_FILE = "users.json"

# ============ DATABASE ============
def load_users():
    if os.path.exists(USERS_FILE):
        try:
            with open(USERS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_users(users):
    with open(USERS_FILE, 'w', encoding='utf-8') as f:
        json.dump(users, f, indent=2, ensure_ascii=False)

# ============ HTML TEMPLATE ============
LOGIN_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Login - PREMIUM PANEL</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }

        body {
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            background: #0a0a0a;
            position: relative;
            overflow: hidden;
        }

        /* Background Image with Shine */
        body::before {
            content: '';
            position: fixed;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: url('https://i.ibb.co/cS22MbDN/photo-AQADe-Q5r-G5-DSe-FZy.jpg') no-repeat center center/cover;
            opacity: 0.25;
            z-index: 0;
            animation: shine 8s ease-in-out infinite;
        }

        @keyframes shine {
            0%, 100% { transform: scale(1) rotate(0deg); }
            50% { transform: scale(1.05) rotate(1deg); }
        }

        .login-container {
            position: relative;
            z-index: 1;
            background: rgba(10, 10, 20, 0.85);
            padding: 50px 40px;
            border-radius: 25px;
            border: 1px solid rgba(108, 59, 255, 0.3);
            max-width: 420px;
            width: 90%;
            text-align: center;
            backdrop-filter: blur(15px);
            box-shadow: 0 0 80px rgba(108, 59, 255, 0.15);
        }

        /* Logo */
        .logo {
            width: 100px;
            height: 100px;
            margin: 0 auto 15px;
            display: block;
            border-radius: 50%;
            border: 2px solid rgba(108, 59, 255, 0.4);
            padding: 5px;
            object-fit: cover;
        }

        .title {
            font-size: 28px;
            font-weight: 800;
            background: linear-gradient(135deg, #6c3bff, #a855f7);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            letter-spacing: 2px;
            margin-bottom: 5px;
        }

        .subtitle {
            color: #888;
            font-size: 14px;
            margin-bottom: 25px;
            letter-spacing: 1px;
        }

        .input-group {
            margin-bottom: 15px;
            text-align: left;
        }

        .input-group label {
            color: #aaa;
            font-size: 13px;
            display: block;
            margin-bottom: 5px;
            letter-spacing: 0.5px;
        }

        .input-group input {
            width: 100%;
            padding: 12px 15px;
            border-radius: 10px;
            border: 1px solid rgba(255,255,255,0.1);
            background: rgba(255,255,255,0.05);
            color: #fff;
            font-size: 15px;
            outline: none;
            transition: 0.3s;
        }

        .input-group input:focus {
            border-color: #6c3bff;
            background: rgba(108, 59, 255, 0.05);
            box-shadow: 0 0 20px rgba(108, 59, 255, 0.1);
        }

        .login-btn {
            width: 100%;
            padding: 14px;
            background: linear-gradient(135deg, #6c3bff, #8b5cf6);
            color: #fff;
            border: none;
            border-radius: 10px;
            font-size: 18px;
            font-weight: 600;
            cursor: pointer;
            transition: 0.3s;
            margin-top: 10px;
            letter-spacing: 1px;
        }

        .login-btn:hover {
            transform: scale(1.02);
            box-shadow: 0 0 30px rgba(108, 59, 255, 0.3);
        }

        .google-btn {
            width: 100%;
            padding: 12px;
            background: #fff;
            color: #333;
            border: none;
            border-radius: 10px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: 0.3s;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 10px;
            margin-top: 10px;
        }

        .google-btn:hover {
            transform: scale(1.02);
            box-shadow: 0 0 20px rgba(255,255,255,0.1);
        }

        .google-btn img {
            width: 20px;
            height: 20px;
        }

        .or-text {
            color: #555;
            font-size: 14px;
            margin: 15px 0;
            position: relative;
        }

        .or-text::before,
        .or-text::after {
            content: '';
            position: absolute;
            top: 50%;
            width: 30%;
            height: 1px;
            background: #333;
        }

        .or-text::before { left: 0; }
        .or-text::after { right: 0; }

        .register-link {
            color: #6c3bff;
            text-decoration: none;
            font-size: 14px;
            cursor: pointer;
            transition: 0.3s;
        }

        .register-link:hover {
            color: #a855f7;
        }

        .error {
            color: #ff4444;
            font-size: 13px;
            margin: 10px 0;
        }

        .register-form {
            display: none;
            margin-top: 20px;
            padding-top: 20px;
            border-top: 1px solid rgba(255,255,255,0.05);
        }

        .register-form.show {
            display: block;
        }

        .toggle-link {
            color: #6c3bff;
            cursor: pointer;
            font-size: 14px;
        }

        .toggle-link:hover {
            color: #a855f7;
        }

        .footer {
            margin-top: 20px;
            color: #555;
            font-size: 12px;
        }
    </style>
</head>
<body>
    <div class="login-container">
        <!-- Logo -->
        <img src="https://i.ibb.co/Y41XSXdw/photo-AQADeg5r-G5-DSe-FZ.jpg" alt="Logo" class="logo">
        
        <div class="title">✦ PREMIUM PANEL ✦</div>
        <div class="subtitle">Secure Login</div>

        {% if error %}
        <div class="error">{{ error }}</div>
        {% endif %}

        <!-- Login Form -->
        <form method="POST" action="/login" id="loginForm">
            <div class="input-group">
                <label>📧 Email Address</label>
                <input type="email" name="email" placeholder="Enter your email" required>
            </div>
            <div class="input-group">
                <label>🔒 Password</label>
                <input type="password" name="password" placeholder="Enter your password" required>
            </div>
            <button type="submit" class="login-btn">✦ LOGIN ✦</button>
        </form>

        <!-- Google Login Button -->
        <button class="google-btn" onclick="alert('Google Login Coming Soon!')">
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 48 48">
                <path fill="#FFC107" d="M43.611,20.083H42V20H24v8h11.303c-1.649,4.657-6.08,8-11.303,8c-6.627,0-12-5.373-12-12c0-6.627,5.373-12,12-12c3.059,0,5.842,1.154,7.961,3.039l5.657-5.657C34.046,6.053,29.268,4,24,4C12.955,4,4,12.955,4,24c0,11.045,8.955,20,20,20c11.045,0,20-8.955,20-20C44,22.659,43.862,21.35,43.611,20.083z"/>
                <path fill="#FF3D00" d="M6.306,14.691l6.571,4.819C14.655,15.108,18.961,12,24,12c3.059,0,5.842,1.154,7.961,3.039l5.657-5.657C34.046,6.053,29.268,4,24,4C16.318,4,9.656,8.337,6.306,14.691z"/>
                <path fill="#4CAF50" d="M24,44c5.166,0,9.86-1.977,13.409-5.192l-6.19-5.238C29.211,35.091,26.715,36,24,36c-5.202,0-9.619-3.317-11.283-7.946l-6.522,5.025C9.505,39.556,16.227,44,24,44z"/>
                <path fill="#1976D2" d="M43.611,20.083H42V20H24v8h11.303c-0.792,2.237-2.231,4.166-4.087,5.571c0.001-0.001,0.002-0.001,0.003-0.002l6.19,5.238C36.971,39.205,44,34,44,24C44,22.659,43.862,21.35,43.611,20.083z"/>
            </svg>
            Sign in with Google
        </button>

        <div class="or-text">or</div>

        <!-- Register Link -->
        <span class="toggle-link" onclick="toggleRegister()">📝 Create New Account</span>

        <!-- Register Form -->
        <div class="register-form" id="registerForm">
            <form method="POST" action="/register">
                <div class="input-group">
                    <label>👤 Username</label>
                    <input type="text" name="username" placeholder="Choose username" required>
                </div>
                <div class="input-group">
                    <label>📧 Email</label>
                    <input type="email" name="email" placeholder="Enter your email" required>
                </div>
                <div class="input-group">
                    <label>🔒 Create Password</label>
                    <input type="password" name="password" placeholder="Create a password" required>
                </div>
                <button type="submit" class="login-btn">✦ REGISTER ✦</button>
            </form>
            <br>
            <span class="toggle-link" onclick="toggleRegister()">⬅ Back to Login</span>
        </div>

        <div class="footer">© 2024 Premium Panel • Secure Login</div>
    </div>

    <script>
        function toggleRegister() {
            var form = document.getElementById('registerForm');
            var loginForm = document.getElementById('loginForm');
            form.classList.toggle('show');
            loginForm.style.display = loginForm.style.display === 'none' ? 'block' : 'none';
        }
    </script>
</body>
</html>
"""

# ============ ROUTES ============

@app.route('/')
def login():
    return render_template_string(LOGIN_PAGE)

@app.route('/login', methods=['POST'])
def do_login():
    email = request.form.get('email')
    password = request.form.get('password')
    
    users = load_users()
    
    if email in users and users[email]['password'] == password:
        session['user'] = email
        session['username'] = users[email]['username']
        return redirect(url_for('dashboard'))
    
    return render_template_string(LOGIN_PAGE, error="❌ Invalid email or password!")

@app.route('/register', methods=['POST'])
def do_register():
    username = request.form.get('username')
    email = request.form.get('email')
    password = request.form.get('password')
    
    users = load_users()
    
    if email in users:
        return render_template_string(LOGIN_PAGE, error="❌ Email already registered!")
    
    users[email] = {
        "username": username,
        "password": password,
        "joined": str(datetime.now())
    }
    save_users(users)
    
    session['user'] = email
    session['username'] = username
    return redirect(url_for('dashboard'))

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Dashboard</title>
        <style>
            * {{ margin:0; padding:0; box-sizing:border-box; font-family:'Segoe UI',sans-serif; }}
            body {{ background:#0a0a0a; color:#fff; display:flex; justify-content:center; align-items:center; height:100vh; }}
            .container {{ text-align:center; background:rgba(20,20,40,0.8); padding:50px; border-radius:20px; border:1px solid #6c3bff; }}
            h1 {{ color:#6c3bff; font-size:40px; }}
            .welcome {{ font-size:24px; margin:20px 0; }}
            .logout {{ color:#ff4444; text-decoration:none; font-size:18px; }}
            .logout:hover {{ text-decoration:underline; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🔥 WELCOME</h1>
            <p class="welcome">👋 Hello, {session.get('username')}!</p>
            <p>📧 {session.get('user')}</p>
            <a href="/logout" class="logout">🚪 Logout</a>
        </div>
    </body>
    </html>
    """

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# ============ MAIN ============
if __name__ == "__main__":
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port, debug=False)