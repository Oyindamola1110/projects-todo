from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

@app.route('/')
def home(): 
    conn = sqlite3.connect('todo.db')
    cursor = conn.cursor()

    cursor.execute("CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, status INTEGER DEFAULT 0, category TEXT DEFAULT 'General', pinned INTEGER DEFAULT 0)")
    
    cursor.execute("SELECT * FROM tasks ORDER BY pinned DESC, id DESC")
    task_list = cursor.fetchall()

    total_tasks = len(task_list)
    completed_tasks = sum(1 for task in task_list if task[2] == 1)

    conn.close()

    return render_template('index.html', tasks=task_list, total=total_tasks, completed=completed_tasks)

@app.route('/add', methods=['POST'])
def add_task():
    new_title = request.form['task_title']
    category = request.form.get('category', 'General')

    conn = sqlite3.connect('todo.db')
    cursor = conn.cursor()

    cursor.execute("INSERT INTO tasks (title, category) VALUES(?, ?)", (new_title, category))
    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/delete/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    conn = sqlite3.connect('todo.db')
    cursor = conn.cursor()

    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/delete_all', methods=['POST'])
def delete_all():
    conn = sqlite3.connect('todo.db')
    cursor = conn.cursor()

    cursor.execute("DELETE FROM tasks")

    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/complete/<int:task_id>', methods=['POST'])
def toggle_complete(task_id):
    conn = sqlite3.connect('todo.db')  
    cursor = conn.cursor()

    cursor.execute("UPDATE tasks SET status = 1 - status WHERE id = ?", (task_id,))

    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/pin/<int:task_id>', methods=['POST'])
def toggle_pin(task_id):
    conn = sqlite3.connect('todo.db')
    cursor = conn.cursor()

    cursor.execute("UPDATE tasks SET pinned = 1 - pinned WHERE id = ?", (task_id,))

    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True) 