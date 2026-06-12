from flask import Flask, render_template
from models.db import get_db_connection

app = Flask(__name__)

@app.route('/')
def home():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    conn.close()

    return render_template('index.html', students=students)

if __name__ == '__main__':
    app.run(debug=True)