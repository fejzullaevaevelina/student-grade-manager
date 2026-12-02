from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

students = []

def calculate_average(scores):
    if not scores:
        return 0
    total = sum(scores)
    count = len(scores)
    return total / count

def get_highest_grade(grades):
    if not grades:
        return 0
    return max(grades)

def is_valid_grade(grade):
    return isinstance(grade, int) and 0 <= grade <= 100

def get_status(grade):
    if is_valid_grade(grade):
        return "Passed" if grade >= 60 else "Failed"

@app.route('/')
def index():
    return render_template_string('''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Student Records</title>
        </head>
        <body>
            <h1>Student Records</h1>
            <form method="post">
                <label for="name">Name:</label>
                <input type="text" id="name" name="name"><br><br>
                <label for="grade">Grade:</label>
                <input type="number" id="grade" name="grade"><br><br>
                <input type="submit" value="Add Student">
            </form>
            <table border="1">
                <tr>
                    <th>ID</th>
                    <th>Name</th>
                    <th>Grade</th>
                    <th>Delete</th>
                </tr>
                {% for student in students %}
                <tr>
                    <td>{{ student['id'] }}</td>
                    <td>{{ student['name'] }}</td>
                    <td>{{ student['grade'] }}</td>
                    <td><a href="/delete/{{ student['id'] }}">Delete</a></td>
                </tr>
                {% endfor %}
            </table>
            <h2>Statistics</h2>
            <p>Number of Students: {{ count_students() }}</p>
            <p>Average Grade: {{ average_grade() }}</p>
            <p>Highest Grade: {{ highest_grade() }}</p>
            <p>Passed Students: {{ passed_students_count() }}</p>
            <p>Failed Students: {{ failed_students_count() }}</p>
        </body>
        </html>
    ''')

@app.route('/', methods=['POST'])
def add_student():
    name = request.form['name']
    grade = request.form['grade']
    try:
        grade = int(grade)
        if not name or not grade or grade < 0 or grade > 100:
            return "Invalid input. Please enter a valid name and grade."
        students.append({'id': len(students) + 1, 'name': name, 'grade': grade})
        return redirect('/')
    except ValueError:
        return "Invalid input. Please enter a valid integer grade."

@app.route('/average_grade')
def average_grade():
    if not students:
        return "No students registered."
    total_grade = sum(student['grade'] for student in students)
    average_grade = calculate_average(total_grade)
    return f"Average Grade: {average_grade:.2f}"

@app.route('/highest_grade')
def highest_grade():
    if not students:
        return "No students registered."
    highest_grade = get_highest_grade(students)
    return f"Highest Grade: {highest_grade}"

@app.route('/count_students')
def count_students():
    return f"Number of Students: {len(students)}"

@app.route('/delete/<int:id>')
def delete_student(id):
    global students
    students = [student for student in students if student['id'] != id]
    return redirect('/')

@app.route('/passed_students_count')
def passed_students_count():
    return f"Passed Students: {len([student for student in students if get_status(student['grade']) == 'Passed'])}"

@app.route('/failed_students_count')
def failed_students_count():
    return f"Failed Students: {len([student for student in students if get_status(student['grade']) == 'Failed'])}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
