from flask import Flask, render_template, request, redirect
import sqlite3


app = Flask(__name__)
@app.route('/')
def index():
    conn = sqlite3.connect("habits.db")
    db = conn.cursor()
    db.execute('SELECT id, name FROM habits')
    habits = db.fetchall()
    conn.close()
    return render_template('index.html', habits=habits)

# Route to handle form submission POST
@app.route('/add', methods=['POST'])
def add_habit():
    habit = request.form.get('habit')
    conn = sqlite3.connect("habits.db")
    db = conn.cursor()
    db.execute('INSERT INTO habits (name) VALUES (?)', (habit,))
    conn.commit()
    conn.close()
    return redirect('/')

#delete habit
@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    conn = sqlite3.connect("habits.db")
    db = conn.cursor()
    db.execute('DELETE FROM habits WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
