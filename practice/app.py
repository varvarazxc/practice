from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DB = 'inspections.db'

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    year = request.args.get('year', '')
    status = request.args.get('status', '')

    query = 'SELECT * FROM inspections WHERE 1=1'
    params = []
    if year:
        query += " AND strftime('%Y', check_date) = ?"
        params.append(year)
    if status:
        query += ' AND status = ?'
        params.append(status)
    query += ' ORDER BY check_date DESC'

    conn = get_db()
    rows = conn.execute(query, params).fetchall()
    conn.close()
    return render_template('index.html', rows=rows, year=year, status=status)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        conn = get_db()
        conn.execute(
            'INSERT INTO inspections (object_name, inn, check_date, check_type, violation, status) VALUES (?, ?, ?, ?, ?, ?)',
            (request.form['object_name'], request.form['inn'], request.form['check_date'],
             request.form['check_type'], request.form['violation'], request.form['status'])
        )
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db()
    conn.execute('DELETE FROM inspections WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)

