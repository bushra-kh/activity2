from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

students = [
    {'id': 1, 'name': 'Ali', 'email': 'ali@gml.com', 'department': 'cs'},
    {'id': 2, 'name': 'Bob', 'email': 'bob@elp.com', 'department': 'math'},
]
_next_id = 3


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/add', methods=['GET', 'POST'])
def add_student():
    global _next_id
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        department = request.form.get('department', '').strip()
        if name and email:
            students.append({'id': _next_id, 'name': name, 'email': email, 'department': department})
            _next_id += 1
            return redirect(url_for('view_students'))
    return render_template('add.html')


@app.route('/search')
def search_student():
    email = request.args.get('email')
    student = None
    if email:
        for s in students:
            if s.get('email') == email:
                student = s
                break
    return render_template('search.html', student=student, query_email=email)


@app.route('/view')
def view_students():
    return render_template('view.html', students=students)


if __name__ == '__main__':
    app.run(debug=True)
