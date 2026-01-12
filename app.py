import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DB_NAME = "sistem_krs.db" # Nama database baru

def connectDb():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = connectDb()
    # Membuat tabel mahasiswa dengan kolom: nama, sks, Matakuliah, semester
    conn.execute("CREATE TABLE IF NOT EXISTS mahasiswa ( \
        id INTEGER PRIMARY KEY AUTOINCREMENT, \
        namadosen VARCHAR(100) NOT NULL, \
        sks VARCHAR(20) NOT NULL, \
        Matakuliah VARCHAR(20) NOT NULL, \
        semester INTEGER NOT NULL \
    )")
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = connectDb()
    # Mengambil semua data mahasiswa
    data_mahasiswa = conn.execute("SELECT * FROM mahasiswa").fetchall()
    conn.close()
    return render_template('index.html', mahasiswa=data_mahasiswa)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        # Mengambil data dari form
        namadosen = request.form['namadosen']
        sks = request.form['sks']
        Matakuliah = request.form['Matakuliah']
        semester = request.form['semester']
        
        conn = connectDb()
        conn.execute("INSERT INTO mahasiswa (namadosen, sks, Matakuliah, semester) VALUES (?, ?, ?, ?)", 
                     (namadosen, sks, Matakuliah, semester))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = connectDb()
    mhs = conn.execute("SELECT * FROM mahasiswa WHERE id = ?", (id,)).fetchone()
    
    if not mhs:
        return "Data tidak ditemukan", 404

    if request.method == 'POST':
        namadosen = request.form['namadosen']
        sks = request.form['sks']
        Matakuliah = request.form['Matakuliah']
        semester = request.form['semester']
        
        conn.execute("UPDATE mahasiswa SET namadosen = ?, sks = ?, Matakuliah = ?, semester = ? WHERE id = ?", 
                     (namadosen, sks, Matakuliah, semester, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    conn.close()
    return render_template('edit.html', mhs=mhs)

@app.route('/delete/<int:id>')
def delete(id):
    conn = connectDb()
    conn.execute("DELETE FROM mahasiswa WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)