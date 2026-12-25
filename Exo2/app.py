from flask import Flask, render_template 
import json 
app = Flask(__name__)

PERSONS = [
    {"id": 1, "nom": "JOHN",   "prenom": "DOE",     "points": 15},
    {"id": 2, "nom": "BOB",    "prenom": "CARLTON", "points": 9},
    {"id": 3, "nom": "RAYANE", "prenom": "SMITH",   "points": 13}, 
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/getData')
def doGetData():
    persons_JSON = json.dumps(PERSONS)
    return persons_JSON

if __name__ == '__main__':
    app.run(debug=True,port=5000)