from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Пример коллекции: список студентов
students = [
    {"id": 1, "name": "Иван", "age": 20},
    {"id": 2, "name": "Мария", "age": 22},
    {"id": 3, "name": "Петр", "age": 21}
]

# Главная страница с отображением всех студентов
@app.route('/')
def index():
    return render_template('index.html', students=students)

# Страница для добавления нового студента
@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        new_id = len(students) + 1  # Генерация нового id
        students.append({"id": new_id, "name": name, "age": int(age)})
        return redirect(url_for('index'))
    return render_template('add_student.html')

# Удаление студента по id
@app.route('/delete/<int:id>')
def delete_student(id):
    global students
    students = [student for student in students if student['id'] != id]
    return redirect(url_for('index'))

# Поиск студента по имени
@app.route('/search', methods=['GET', 'POST'])
def search_student():
    if request.method == 'POST':
        name = request.form['name']
        found_students = [student for student in students if name.lower() in student['name'].lower()]
        return render_template('index.html', students=found_students)
    return render_template('search_student.html')

# Сортировка студентов по имени или возрасту
@app.route('/sort/<field>')
def sort_students(field):
    sorted_students = sorted(students, key=lambda x: x[field])
    return render_template('index.html', students=sorted_students)

if __name__ == "__main__":
    app.run(debug=True)
