from flask import Flask
import mysql.connector
import os

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

@app.route('/')
def home():
    return "Welcome to Docker Compose Multi-container Application!"

@app.route('/db')
def database():

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees")
    result = cursor.fetchone()

    cursor.close()
    conn.close()

    return f"Connected to MySQL Database! Version: {result[0]}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)