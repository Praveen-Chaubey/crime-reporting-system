from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def create_table():
    conn = sqlite3.connect('crime.db')
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS complaints(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        crime_type TEXT,
        location TEXT,
        description TEXT
    )
    """)

    conn.commit()
    conn.close()

create_table()

@app.route('/', methods=['GET','POST'])
def index():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        crime_type = request.form['crime_type']
        location = request.form['location']
        description = request.form['description']

        conn = sqlite3.connect('crime.db')
        cur = conn.cursor()

        cur.execute("""
        INSERT INTO complaints
        (name,email,crime_type,location,description)
        VALUES(?,?,?,?,?)
        """,
        (name,email,crime_type,location,description))

        conn.commit()
        conn.close()

        return redirect('/complaints')

    return render_template('index.html')


@app.route('/complaints')
def complaints():

    conn = sqlite3.connect('crime.db')
    cur = conn.cursor()

    cur.execute("SELECT * FROM complaints")

    data = cur.fetchall()

    conn.close()

    return render_template('complaints.html',
                           complaints=data)

if __name__ == '__main__':
    app.run(debug=True)