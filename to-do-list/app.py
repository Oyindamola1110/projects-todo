from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

@app.route('/')
def home(): 

    conn = sqlite3.connect('todo.db')
    cursor = conn.cursor()

    cursor.execute("CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, status INTEGER DEFAULT 0)")
    cursor.execute("SELECT * FROM tasks")
    task_list = cursor.fetchall()

    conn.close()

    return render_template('index.html', tasks= task_list)

@app.route('/add', methods=['POST'])

def add_task():
        new_title = request.form['task_title']

        conn = sqlite3.connect('todo.db')
        cursor = conn.cursor()

        cursor.execute("INSERT INTO tasks (title) VALUES(?)",(new_title,))
        conn.commit()

        conn.close()

        return redirect('/')

@app.route('/delete/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    conn =sqlite3.connect('todo.db')
    cursor = conn.cursor()

    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)