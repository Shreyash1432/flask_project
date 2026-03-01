from flask import Flask, redirect, render_template, request, jsonify, url_for 
from dotenv import load_dotenv
import os
import pymongo


load_dotenv()
MINGO_URI = os.getenv('MINGO_URI')

client = pymongo.MongoClient("mongodb+srv://dummy:1234@cluster0.gcoc7xp.mongodb.net/?appName=Cluster0")
db = client.dummy
collection = db["users"]

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    try:
        name = request.form["name"]
        email = request.form["email"]

        # Insert into MongoDB
        collection.insert_one({
            "name": name,
            "email": email
        })

        return redirect(url_for("success"))

    except Exception as e:
        return render_template("index.html", error=str(e))

@app.route("/success")
def success():
    return render_template("success.html")

if __name__ == "__main__":
    app.run(debug=True)