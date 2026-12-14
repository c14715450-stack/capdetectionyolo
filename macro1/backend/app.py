from flask import Flask, request, jsonify, render_template, redirect, url_for
import mysql.connector
import os

app = Flask(__name__)

def init_db():
    # Connect to MySQL without specifying a database
    conn = mysql.connector.connect(
        host="127.0.0.1",  # Use 127.0.0.1 to force TCP/IP
        user="root",
        password="root"
    )
    cursor = conn.cursor()

    # Create the database if it doesn't exist
    cursor.execute("CREATE DATABASE IF NOT EXISTS pet_match")
    cursor.execute("USE pet_match")

    # Create tables
    cursor.execute('''CREATE TABLE IF NOT EXISTS users (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        username VARCHAR(255) UNIQUE,
                        password VARCHAR(255))''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS pet_preferences (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        username VARCHAR(255),
                        pet_type VARCHAR(255),
                        pet_size VARCHAR(255))''')
    conn.commit()
    conn.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        data = request.form
        username = data.get("username")
        password = data.get("password")
        conn = mysql.connector.connect(
            host="127.0.0.1",  # Use 127.0.0.1 to force TCP/IP
            user="root",
            password="root",
            database="pet_match"
        )
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
            conn.commit()
            return redirect(url_for("save_preferences"))  # Redirect to pet selection
        except mysql.connector.IntegrityError:
            return render_template("register.html", error="Username already exists! Try another.")
        finally:
            conn.close()
    return render_template("register.html")

@app.route("/pets", methods=["GET", "POST"])
def save_preferences():
    if request.method == "POST":
        data = request.form
        print("Form Data:", data)  # Debugging
        username = data.get("username")
        pet_type = data.get("pet_type")
        pet_size = data.get("pet_size")
        print("Username:", username, "Pet Type:", pet_type, "Pet Size:", pet_size)  # Debugging

        conn = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="root",
            database="pet_match"
        )
        cursor = conn.cursor()
        try:
            print("Inserting into database:", username, pet_type, pet_size)  # Debugging
            cursor.execute(
                "INSERT INTO pet_preferences (username, pet_type, pet_size) VALUES (%s, %s, %s)",
                (username, pet_type, pet_size)
            )
            conn.commit()
        except mysql.connector.Error as err:
            print("Database Error:", err)
        finally:
            conn.close()
        return redirect(url_for("questions"))
    return render_template("2ndpage.html")

@app.route("/questions")
def questions():
    conn = mysql.connector.connect(
        host="127.0.0.1",  # Use 127.0.0.1 to force TCP/IP
        user="root",
        password="root",
        database="pet_match"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM pet_preferences")
    pets = cursor.fetchall()
    conn.close()
    return render_template("3rdpage.html", pets=pets)

@app.route("/get_pets", methods=["GET"])
def get_pets():
    conn = mysql.connector.connect(
        host="127.0.0.1",  # Use 127.0.0.1 to force TCP/IP
        user="root",
        password="root",
        database="pet_match"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM pet_preferences")
    pets = cursor.fetchall()
    conn.close()
    return jsonify(pets)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
