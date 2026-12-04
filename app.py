import sqlite3
from flask import Flask, render_template, request
from database import init_db

app = Flask(__name__)
init_db()

#def get_all_tasks():
#    conn = sqlite3.connect('tasks.db')
#    cursor = conn.cursor()
#    cursor.execute('SELECT id, title, done FROM tasks')
#    rows = cursor.fetchall()
#    conn.close()
#    return [{"id": row[0], "title": row[1], "done": bool(row[2])} for row in rows]

#def add_task_to_db(title):
#    conn = sqlite3.connect('tasks.db')
#    cursor = conn.cursor()
#    cursor.execute('INSERT INTO tasks (title, done) VALUES (?, ?)', (title, False))
#    conn.commit()
#    conn.close()

##def delete_task_from_db(task_id):
 #   conn = sqlite3.connect('tasks.db')
 #   cursor = conn.cursor()
#   cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
#    conn.commit()
#    conn.close()

#def toggle_task_in_db(task_id):
#    conn = sqlite3.connect('tasks.db')
#    cursor = conn.cursor()
#    cursor.execute('UPDATE tasks SET done = NOT done WHERE id = ?', (task_id,))
#   conn.commit()
#    conn.close()

#@app.route("/", methods=["GET", "POST"])
#def home():
#    if request.method == "POST":
#        if "task_input" in request.form:
#            new_task_title = request.form.get("task_input")
#            if new_task_title:
#                add_task_to_db(new_task_title)
#        elif "delete_index" in request.form:
#            task_id = int(request.form.get("delete_index"))
#            delete_task_from_db(task_id)
#        elif "toggle_index" in request.form:
#            task_id = int(request.form.get("toggle_index"))
#            toggle_task_in_db(task_id)
#    tasks = get_all_tasks()
#    return render_template("index.html", name="Данилка", tasks=tasks)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)
