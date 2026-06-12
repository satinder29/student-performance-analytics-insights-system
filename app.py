from flask import Flask, render_template
from flask import request, redirect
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

@app.route('/add_student', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        reg_no = request.form['registration_no']
        name = request.form['name']
        gender = request.form['gender']
        age = request.form['age']
        city = request.form['city']
        course = request.form['course']
        specialization = request.form['specialization']
        year = request.form['year']
        semester = request.form['semester']

        conn = get_db_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO students 
        (registration_no, name, gender, age, city, course, specialization, year, semester)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        values = (reg_no, name, gender, age, city, course, specialization, year, semester)

        cursor.execute(query, values)
        conn.commit()
        conn.close()

        return redirect('/')

    return render_template('add_student.html')

if __name__ == '__main__':
    app.run(debug=True)