import os
import time
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'super-secret-key-for-deception-system'

# Configuration
LOG_FILE = 'logs.txt'
MAX_ATTEMPTS = 5
BLOCK_TIME = 60  # seconds

# In-memory storage for blocked IPs (for simplicity, using a dict)
# In a real app, use a DB or Redis
blocked_ips = {}
login_attempts = {}

def log_activity(ip, activity):
    """Logs activity to a text file with timestamp."""
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
    log_entry = f"[{timestamp}] IP: {ip} | Activity: {activity}\n"
    
    with open(LOG_FILE, 'a') as f:
        f.write(log_entry)

def is_blocked(ip):
    """Checks if an IP is currently blocked."""
    if ip in blocked_ips:
        if time.time() < blocked_ips[ip]:
            return True
        else:
            # Block expired
            del blocked_ips[ip]
    return False

@app.before_request
def check_ip():
    """Middleware to check if the requester's IP is blocked."""
    ip = request.remote_addr
    if is_blocked(ip):
        return "Your IP has been temporarily blocked due to suspicious activity. Please try again later.", 403

@app.route('/')
def index():
    """Home page - Safe zone."""
    return render_template('index.html')

@app.route('/admin-login', methods=['GET', 'POST'])
def admin_login():
    """Trap page - Any interaction is suspicious."""
    ip = request.remote_addr
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Track login attempts
        login_attempts[ip] = login_attempts.get(ip, 0) + 1
        
        # Log the failed (fake) login attempt
        log_activity(ip, f"SUSPICIOUS: Failed login attempt (Username: {username}, Password: {password})")
        
        if login_attempts[ip] >= MAX_ATTEMPTS:
            blocked_ips[ip] = time.time() + BLOCK_TIME
            log_activity(ip, f"ALERT: IP Blocked for {BLOCK_TIME}s after {MAX_ATTEMPTS} attempts.")
            return "Too many failed attempts. Your IP is blocked.", 403
            
        flash('Invalid credentials. This incident has been reported.', 'error')
        return redirect(url_for('admin_login'))
    
    # Log page visit
    log_activity(ip, "SUSPICIOUS: Visited fake admin login page")
    return render_template('admin_login.html')

@app.route('/dashboard')
def dashboard():
    """Dashboard to view logs."""
    logs = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, 'r') as f:
            # Filter out empty lines and whitespace
            logs = [line.strip() for line in f.readlines() if line.strip()]
            # Reverse logs to show latest first
            logs.reverse()
            # Only show latest 7 logs
            logs = logs[:7]
            
    return render_template('dashboard.html', logs=logs)

if __name__ == '__main__':
    # Ensure log file exists
    if not os.path.exists(LOG_FILE):
        open(LOG_FILE, 'w').close()
        
    app.run(debug=True, port=5000)
