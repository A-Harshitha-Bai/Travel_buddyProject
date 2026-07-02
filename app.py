from flask import Flask, render_template, request, redirect, session
import mysql.connector

app = Flask(__name__)
app.secret_key = "travelbuddy"

# ---------------- DATABASE ----------------
def db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="system",
        database="internship"
    )

# ---------------- LOGIN ----------------
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        conn = db()
        cur = conn.cursor(dictionary=True)

        cur.execute("SELECT * FROM users_buddy WHERE email=%s AND password=%s",
                    (email, password))
        user = cur.fetchone()
        conn.close()

        if user:
            session['user'] = user['name']
            session['role'] = 'user'
            return redirect('/home')   # ✅ Bypass info page entirely

        return render_template("login.html", error="Invalid Login. Please check your credentials.")

    return render_template("login.html")

# ---------------- ADMIN LOGIN ----------------
@app.route('/admin', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        if email == 'admin@travelbuddy.com' and password == 'admin123':
            session['user'] = 'Admin'
            session['role'] = 'admin'
            return redirect('/home')

        return render_template("admin_login.html", error="Invalid Admin Credentials.")

    return render_template("admin_login.html")


# ---------------- REGISTER ----------------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        conn = db()
        cur = conn.cursor()

        try:
            cur.execute("""
                INSERT INTO users_buddy (name, email, password)
                VALUES (%s, %s, %s)
            """, (name, email, password))

            conn.commit()
            conn.close()
            return redirect('/')
        except mysql.connector.Error as err:
            conn.close()
            if err.errno == 1062:
                return render_template("register.html", error="This email is already registered. Please try another one.")
            return render_template("register.html", error="An error occurred during registration. Please try again.")

    return render_template("register.html")


# ---------------- INFO PAGE (NEW) ----------------
@app.route('/info')
def info():
    if 'user' not in session:
        return redirect('/')

    return render_template("info.html", user=session['user'])


# ---------------- HOME ----------------
@app.route('/home')
def home():
    if 'user' not in session:
        return redirect('/')

    conn = db()
    cur = conn.cursor(dictionary=True)

    cur.execute("SELECT * FROM plans")
    plans = cur.fetchall()

    conn.close()

    return render_template("home.html", plans=plans, user=session['user'], role=session.get('role', 'user'))


# ---------------- ADD PLAN ----------------
@app.route('/add', methods=['GET', 'POST'])
def add():
    if 'user' not in session or session.get('role') != 'admin':
        return redirect('/home')

    if request.method == 'POST':
        name = request.form['name']
        source = request.form['source']
        destination = request.form['destination']
        days = request.form['days']
        date = request.form['date']
        mode = request.form['mode']

        description = f"{days} day trip from {source} to {destination}"

        conn = db()
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO plans (name, source, destination, days, date, description, mode)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (name, source, destination, days, date, description, mode))

        conn.commit()
        conn.close()

        return redirect('/home')

    return render_template("add.html")


# ---------------- JOIN ----------------
@app.route('/join/<int:id>')
def join(id):
    if 'user' not in session:
        return redirect('/')

    conn = db()
    cur = conn.cursor(dictionary=True)

    cur.execute("SELECT * FROM plans WHERE id=%s", (id,))
    plan = cur.fetchone()

    if not plan:
        conn.close()
        return "Plan not found ❌"
        
    cur.execute("""
        INSERT INTO requests (traveler_name, plan_destination)
        VALUES (%s, %s)
    """, (session['user'], plan['destination']))
    
    conn.commit()
    conn.close()

    return render_template("joined.html", plan=plan)


# ---------------- DELETE ----------------
@app.route('/delete/<int:id>')
def delete(id):
    if 'user' not in session or session.get('role') != 'admin':
        return redirect('/home')

    conn = db()
    cur = conn.cursor()

    cur.execute("DELETE FROM plans WHERE id=%s", (id,))

    conn.commit()
    conn.close()

    return redirect('/home')


# ---------------- LOGOUT ----------------
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

# ---------------- REQUESTS ----------------
@app.route('/requests')
def view_requests():
    if 'user' not in session or session.get('role') != 'admin':
        return redirect('/home')

    conn = db()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM requests")
    reqs = cur.fetchall()
    conn.close()

    return render_template("requests.html", reqs=reqs)

@app.route('/delete_request/<int:id>')
def delete_request(id):
    if 'user' not in session or session.get('role') != 'admin':
        return redirect('/home')

    conn = db()
    cur = conn.cursor()
    cur.execute("DELETE FROM requests WHERE id=%s", (id,))
    conn.commit()
    conn.close()

    return redirect('/requests')

# ---------------- VIEW REQUEST ----------------
@app.route('/view_request/<int:id>')
def view_request(id):
    if 'user' not in session or session.get('role') != 'admin':
        return redirect('/home')

    conn = db()
    cur = conn.cursor(dictionary=True)
    
    cur.execute("SELECT * FROM requests WHERE id=%s", (id,))
    req = cur.fetchone()
    
    plan = None
    if req:
        cur.execute("SELECT * FROM plans WHERE destination=%s", (req['plan_destination'],))
        plan = cur.fetchone()
        
    conn.close()
    
    if not req:
        return redirect('/requests')

    return render_template("view_request.html", req=req, plan=plan)

if __name__ == '__main__':
    app.run(debug=True)