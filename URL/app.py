from flask import Flask, request, redirect, render_template
import sqlite3
import random
import string

app = Flask(__name__)

# Database setup
def init_db():
    conn = sqlite3.connect('urls.db')
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS urls(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        long_url TEXT NOT NULL,
        short_code TEXT UNIQUE
    )
    ''')

    conn.commit()
    conn.close()


# Generate random short code
def generate_short_code(length=6):
    characters = string.ascii_letters + string.digits

    return ''.join(
        random.choice(characters)
        for i in range(length)
    )


# Home page
@app.route('/')
def home():
    return render_template("index.html")


# API for shortening URL
@app.route('/shorten', methods=['POST'])
def shorten():

    long_url = request.form['long_url']

    short_code = generate_short_code()

    conn = sqlite3.connect('urls.db')
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO urls (long_url, short_code) VALUES (?,?)",
        (long_url, short_code)
    )

    conn.commit()
    conn.close()

    short_url = request.host_url + short_code

    return render_template(
        "index.html",
        short_url=short_url
    )


# Redirect route
@app.route('/<short_code>')
def redirect_url(short_code):

    conn = sqlite3.connect('urls.db')
    cursor = conn.cursor()

    cursor.execute(
        "SELECT long_url FROM urls WHERE short_code=?",
        (short_code,)
    )

    result = cursor.fetchone()

    conn.close()

    if result:
        return redirect(result[0])

    return "URL not found"


if __name__ == '__main__':
    init_db()
    app.run(debug=True)