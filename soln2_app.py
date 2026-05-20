from flask import Flask, render_template, request
from pymongo import MongoClient

app = Flask(__name__)

MONGO_URI = "YOUR_MONGODB_ATLAS_CONNECTION_STRING"

client = MongoClient(MONGO_URI)
db = client["student_db"]
collection = db["students"]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    try:
        name = request.form['name']
        email = request.form['email']

        collection.insert_one({
            "name": name,
            "email": email
        })

        return render_template('success.html')

    except Exception as e:
        return render_template('index.html', error=str(e))

if __name__ == '__main__':
    app.run(port=8081, debug=True)