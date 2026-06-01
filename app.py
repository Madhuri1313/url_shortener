from flask import Flask, request, redirect, render_template
import sqlite3
import string
import random

app = Flask(__name__)

# ----------------------------
# DATABASE SETUP
# ----------------------------
def init_db():
    conn = sqlite3.connect("urls.db")
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            long_url TEXT NOT NULL,
            short_code TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

init_db()

# ----------------------------
# GENERATE SHORT CODE
# ----------------------------
def generate_code():
    chars = string.ascii_letters + string.digits

    while True:
        short_code = ''.join(random.choice(chars) for _ in range(6))

        conn = sqlite3.connect("urls.db")
        c = conn.cursor()

        c.execute(
            "SELECT * FROM urls WHERE short_code=?",
            (short_code,)
        )

        exists = c.fetchone()

        conn.close()

        if not exists:
            return short_code

# ----------------------------
# HOME PAGE
# ----------------------------
@app.route('/')
def home():

    conn = sqlite3.connect("urls.db")
    c = conn.cursor()

    c.execute(
        "SELECT long_url, short_code FROM urls ORDER BY id DESC"
    )

    urls = c.fetchall()

    conn.close()

    return render_template(
    "index.html",
    urls=urls
)

# ----------------------------
# CREATE SHORT URL
# ----------------------------
@app.route('/shorten', methods=['POST'])
def shorten():

    long_url = request.form['url']

    short_code = generate_code()

    conn = sqlite3.connect("urls.db")
    c = conn.cursor()

    c.execute(
        "INSERT INTO urls (long_url, short_code) VALUES (?, ?)",
        (long_url, short_code)
    )

    conn.commit()
    conn.close()

    return redirect('/')

# ----------------------------
# DELETE URL
# ----------------------------
@app.route('/delete/<short_code>')
def delete_url(short_code):

    conn = sqlite3.connect("urls.db")
    c = conn.cursor()

    c.execute(
        "DELETE FROM urls WHERE short_code=?",
        (short_code,)
    )

    conn.commit()
    conn.close()

    return redirect('/')

# ----------------------------
# REDIRECT ROUTE
# ----------------------------
@app.route('/<short_code>')
def redirect_url(short_code):

    conn = sqlite3.connect("urls.db")
    c = conn.cursor()

    c.execute(
        "SELECT long_url FROM urls WHERE short_code=?",
        (short_code,)
    )

    result = c.fetchone()

    conn.close()

    if result:
        return redirect(result[0])

    return "Invalid URL"

# ----------------------------
# RUN APP
# ----------------------------
if __name__ == "__main__":
    app.run(debug=True)