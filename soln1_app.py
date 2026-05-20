from flask import Flask, jsonify
import json

app = Flask(__name__)

@app.route('/api')
def get_data():
    with open('data.json', 'r') as file:
        data = json.load(file)

    return jsonify(data)

if __name__ == '__main__':
    app.run(port=8081,debug=True)