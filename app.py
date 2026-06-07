from flask import Flask, render_template, request, session, redirect
import sqlite3

app = Flask(__name__)

app.secret_key = "skillsync"

@app.route('/', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        )

        user = cursor.fetchone()

        conn.close()

        if user:
            session['email'] = email
            return redirect('/home')
        else:
            return render_template(
                'index.html',
                error="Invalid Email or Password"
            )

    return render_template('index.html')


@app.route('/signup', methods=['GET', 'POST'])
def signup():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users(name,email,password) VALUES(?,?,?)",
            (name, email, password)
        )

        conn.commit()
        conn.close()

        return render_template('home.html')

    return render_template('signup.html')


@app.route('/home')
def home():
    return render_template('home.html')


@app.route('/result', methods=['POST'])
def result():

    skills = request.form['skills']
    role = request.form['role']
    level = request.form['level']

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO roadmap(skills, role, level) VALUES(?,?,?)",
        (skills, role, level)
    )

    conn.commit()
    conn.close()

    return render_template(
        'result.html',
        skills=skills,
        role=role,
        level=level
    )


@app.route('/history')
def history():

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM roadmap")

    roadmaps = cursor.fetchall()

    conn.close()

    return render_template(
        'history.html',
        roadmaps=roadmaps
    )


if __name__ == '__main__':
    app.run(debug=True)