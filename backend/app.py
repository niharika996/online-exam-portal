from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Correct answers
CORRECT_ANSWERS = {
    'q1': 'b',  # Containerization Platform
    'q2': 'a',  # Continuous Integration/Continuous Deployment
    'q3': 'b',  # Ansible
    'q4': 'a',  # Container Orchestration
    'q5': 'a'   # Dockerfile
}

# HTML embedded in Python (no file path issues)
HTML_CONTENT = '''
<!DOCTYPE html>
<html>
<head>
    <title>Online Exam Portal</title>
    <style>
        body { font-family: Arial; margin: 40px; background: #f5f5f5; }
        .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; }
        .login-box { text-align: center; }
        input { padding: 10px; margin: 10px; width: 200px; border: 1px solid #ddd; border-radius: 5px; }
        button { padding: 12px 25px; background: #007cba; color: white; border: none; border-radius: 5px; cursor: pointer; margin: 10px; }
        button:hover { background: #005a87; }
        .question { margin: 20px 0; padding: 20px; border: 2px solid #e0e0e0; border-radius: 8px; background: #fafafa; }
        .hidden { display: none; }
        .timer { background: #ff4444; color: white; padding: 10px; text-align: center; font-weight: bold; border-radius: 5px; }
        .results { text-align: center; padding: 20px; }
        .pass { color: #28a745; }
        .fail { color: #dc3545; }
    </style>
</head>
<body>
    <div class="container">
        <!-- Login Section -->
        <div id="loginSection">
            <div class="login-box">
                <h2>🔐 Online Exam Portal Login</h2>
                <div>
                    <input type="text" id="username" placeholder="Username" value="student"><br>
                    <input type="password" id="password" placeholder="Password" value="password123"><br>
                    <button onclick="login()">Start Exam</button>
                </div>
            </div>
        </div>
        
        <!-- Exam Section -->
        <div id="examSection" class="hidden">
            <div class="timer" id="timer">Time Left: 10:00</div>
            <h2>📝 DevOps Fundamentals Exam</h2>
            
            <div class="question">
                <p><strong>1. What is Docker primarily used for?</strong></p>
                <input type="radio" name="q1" value="a"> A) Virtual Machine Management<br>
                <input type="radio" name="q1" value="b"> B) Containerization Platform<br>
                <input type="radio" name="q1" value="c"> C) Programming Language<br>
                <input type="radio" name="q1" value="d"> D) Database System
            </div>

            <div class="question">
                <p><strong>2. What does CI/CD stand for in DevOps?</strong></p>
                <input type="radio" name="q2" value="a"> A) Continuous Integration/Continuous Deployment<br>
                <input type="radio" name="q2" value="b"> B) Computer Infrastructure/Computer Development<br>
                <input type="radio" name="q2" value="c"> C) Code Integration/Code Deployment<br>
                <input type="radio" name="q2" value="d"> D) Continuous Inspection/Continuous Delivery
            </div>

            <div class="question">
                <p><strong>3. Which tool is used for configuration management?</strong></p>
                <input type="radio" name="q3" value="a"> A) Docker<br>
                <input type="radio" name="q3" value="b"> B) Ansible<br>
                <input type="radio" name="q3" value="c"> C) Jenkins<br>
                <input type="radio" name="q3" value="d"> D) Kubernetes
            </div>

            <div class="question">
                <p><strong>4. What is the main purpose of Kubernetes?</strong></p>
                <input type="radio" name="q4" value="a"> A) Container Orchestration<br>
                <input type="radio" name="q4" value="b"> B) Code Compilation<br>
                <input type="radio" name="q4" value="c"> C) Database Management<br>
                <input type="radio" name="q4" value="d"> D) Network Security
            </div>

            <div class="question">
                <p><strong>5. Which file is used to define Docker containers?</strong></p>
                <input type="radio" name="q5" value="a"> A) Dockerfile<br>
                <input type="radio" name="q5" value="b"> B) Container.yml<br>
                <input type="radio" name="q5" value="c"> C) Docker.config<br>
                <input type="radio" name="q5" value="d"> D) Image.txt
            </div>

            <button onclick="submitExam()" style="background: #28a745; padding: 15px 30px; font-size: 18px;">
                ✅ Submit Exam
            </button>
        </div>

        <!-- Results Section -->
        <div id="resultsSection" class="hidden">
            <div class="results">
                <h2>🎓 Exam Results</h2>
                <div id="resultsContent"></div>
                <button onclick="location.reload()" style="background: #007cba;">
                    Take Another Exam
                </button>
            </div>
        </div>
    </div>

    <script>
        let timeLeft = 600; // 10 minutes

        function login() {
            const username = document.getElementById('username').value;
            const password = document.getElementById('password').value;
            
            fetch('/login', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({username, password})
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    document.getElementById('loginSection').classList.add('hidden');
                    document.getElementById('examSection').classList.remove('hidden');
                    startTimer();
                } else {
                    alert('Login failed! Use: student / password123');
                }
            })
            .catch(error => {
                alert('Error connecting to server: ' + error);
            });
        }

        function startTimer() {
            const timer = setInterval(() => {
                timeLeft--;
                const minutes = Math.floor(timeLeft / 60);
                const seconds = timeLeft % 60;
                document.getElementById('timer').textContent = 
                    `Time Left: ${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}`;
                
                if (timeLeft <= 0) {
                    clearInterval(timer);
                    submitExam();
                }
            }, 1000);
        }

        function submitExam() {
            const answers = {
                q1: document.querySelector('input[name="q1"]:checked')?.value,
                q2: document.querySelector('input[name="q2"]:checked')?.value,
                q3: document.querySelector('input[name="q3"]:checked')?.value,
                q4: document.querySelector('input[name="q4"]:checked')?.value,
                q5: document.querySelector('input[name="q5"]:checked')?.value
            };
            
            fetch('/submit', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(answers)
            })
            .then(response => response.json())
            .then(data => {
                document.getElementById('examSection').classList.add('hidden');
                document.getElementById('resultsSection').classList.remove('hidden');
                
                const passed = data.score >= 60;
                document.getElementById('resultsContent').innerHTML = `
                    <h3 class="${passed ? 'pass' : 'fail'}">
                        Score: ${data.score}/100 - ${passed ? '🎉 PASSED' : '❌ FAILED'}
                    </h3>
                    <p><strong>Correct Answers: ${data.correct}/5</strong></p>
                    <div style="text-align: left; margin: 20px;">
                        <h4>Answer Review:</h4>
                        ${data.details}
                    </div>
                `;
            })
            .catch(error => {
                alert('Error submitting exam: ' + error);
            });
        }
    </script>
</body>
</html>
'''

# Initialize database
def init_db():
    conn = sqlite3.connect('/app/data/exams.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (id INTEGER PRIMARY KEY, username TEXT, password TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS results
                 (id INTEGER PRIMARY KEY, username TEXT, score INTEGER, timestamp TEXT)''')
    
    # Add demo user
    c.execute("INSERT OR IGNORE INTO users (username, password) VALUES (?,?)", 
              ('student', 'password123'))
    conn.commit()
    conn.close()

@app.route('/')
def serve_frontend():
    return HTML_CONTENT

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    conn = sqlite3.connect('/app/data/exams.db')
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE username=? AND password=?", 
              (data['username'], data['password']))
    user = c.fetchone()
    conn.close()
    
    if user:
        return jsonify({'success': True})
    else:
        return jsonify({'success': False})

@app.route('/submit', methods=['POST'])
def submit_exam():
    data = request.json
    correct_count = 0
    
    # Calculate score
    for question, correct_answer in CORRECT_ANSWERS.items():
        if data.get(question) == correct_answer:
            correct_count += 1
    
    score = (correct_count / len(CORRECT_ANSWERS)) * 100
    
    # Store result
    conn = sqlite3.connect('/app/data/exams.db')
    c = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute("INSERT INTO results (username, score, timestamp) VALUES (?,?,?)",
              ('student', score, timestamp))
    conn.commit()
    conn.close()
    
    # Prepare result details
    details = "<ul>"
    question_text = {
        'q1': 'What is Docker primarily used for?',
        'q2': 'What does CI/CD stand for?',
        'q3': 'Which tool is used for configuration management?',
        'q4': 'What is the main purpose of Kubernetes?',
        'q5': 'Which file defines Docker containers?'
    }
    
    for q, correct_ans in CORRECT_ANSWERS.items():
        user_ans = data.get(q, 'Not answered')
        is_correct = user_ans == correct_ans
        status = '✅' if is_correct else '❌'
        details += f"<li><strong>Q{q[-1]}:</strong> {question_text[q]}<br>Your answer: {user_ans.upper() if user_ans else 'None'} | Correct: {correct_ans.upper()} {status}</li>"
    details += "</ul>"
    
    return jsonify({
        'success': True, 
        'score': int(score),
        'correct': correct_count,
        'total': len(CORRECT_ANSWERS),
        'details': details
    })

@app.route('/health')
def health():
    return jsonify({'status': 'OK', 'message': 'Online Exam Portal is running!'})

if __name__ == '__main__':
    # Create data directory
    os.makedirs('/app/data', exist_ok=True)
    init_db()
    print("🚀 Online Exam Portal started successfully!")
    print("📝 Access at: http://localhost:5000")
    print("🔑 Login with: username: 'student', password: 'password123'")
    app.run(host='0.0.0.0', port=5000, debug=False)