from flask import Flask, render_template, redirect
import sqlite3
import requests

app = Flask(__name__)

# Create database table
conn = sqlite3.connect('quotes.db')
c = conn.cursor()

c.execute('''
CREATE TABLE IF NOT EXISTS quotes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    text TEXT
)
''')

conn.commit()
conn.close()


@app.route('/')
def home():

    conn = sqlite3.connect('quotes.db')
    c = conn.cursor()

    c.execute("SELECT * FROM quotes")
    quotes = c.fetchall()

    conn.close()

    return render_template('index.html', quotes=quotes)


@app.route('/get_quote')
def get_quote():

    response = requests.get("https://dummyjson.com/quotes/random")
    data = response.json()

    quote = data['quote']

    conn = sqlite3.connect('quotes.db')
    c = conn.cursor()

    c.execute("INSERT INTO quotes (text) VALUES (?)", (quote,))
    conn.commit()

    conn.close()

    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)