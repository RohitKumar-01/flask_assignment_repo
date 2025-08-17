from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
import certifi

app = Flask(__name__)


client = MongoClient(
    "mongodb+srv://newdb:Rohit%40123@cluster0.8zedu5l.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0",
    tlsCAFile=certifi.where()
)


db = client["flask_db"]  
collection = db["students"]

@app.route("/", methods=["GET", "POST"])
def form():
    if request.method == "POST":
        try:
            name = request.form["name"]
            email = request.form["email"]

            collection.insert_one({"name": name, "email": email})

        
            return redirect(url_for("success"))

        except Exception as e:
      
            return render_template("form.html", error=str(e))

    return render_template("form.html")

@app.route("/success")
def success():
    return render_template("success.html")

if __name__ == "__main__":
    app.run(debug=True)
