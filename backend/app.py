from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector

from reasoning import hybrid_reasoning
from distributed_training import run_training

app = Flask(__name__)
CORS(app)


# ---------------------------------------
# MYSQL CONNECTION
# ---------------------------------------

def get_db_connection():

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="712707",
        database="neuro_symbolic_ai"
    )

    return conn


# ---------------------------------------
# HOME ROUTE
# ---------------------------------------

@app.route('/')
def home():

    return jsonify({
        "message": "Neuro-Symbolic AI Backend Running",
        "routes":[
            "/add_rule",
            "/rules",
            "/predict",
            "/train"
        ]
    })


# ---------------------------------------
# ADD RULE TO KNOWLEDGE BASE
# ---------------------------------------

@app.route('/add_rule', methods=['POST'])
def add_rule():

    data = request.json

    condition = data['condition']
    result = data['result']

    conn = get_db_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO rules(condition_text,result_text)
    VALUES(%s,%s)
    """

    cursor.execute(query,(condition,result))

    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({"message":"Rule stored in MySQL successfully"})


# ---------------------------------------
# GET ALL RULES
# ---------------------------------------

@app.route('/rules', methods=['GET'])
def get_rules():

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM rules")

    rules = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(rules)


# ---------------------------------------
# PREDICTION USING NEURO SYMBOLIC MODEL
# ---------------------------------------

@app.route('/predict', methods=['POST'])
def predict():

    data = request.json

    age = int(data['age'])
    glucose = int(data['glucose'])
    bp = int(data['bp'])

    # AI reasoning
    result = hybrid_reasoning(age,glucose,bp)

    conn = get_db_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO predictions(age,glucose,bp,prediction)
    VALUES(%s,%s,%s,%s)
    """

    cursor.execute(query,(age,glucose,bp,result))

    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({"prediction":result})


# ---------------------------------------
# GET PREDICTION HISTORY
# ---------------------------------------

@app.route('/history', methods=['GET'])
def history():

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM predictions")

    history = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(history)


# ---------------------------------------
# RUN DISTRIBUTED TRAINING
# ---------------------------------------

@app.route('/train')
def train():

    results = run_training()

    return jsonify({
        "training_status":"completed",
        "details":results
    })


# ---------------------------------------
# RUN SERVER
# ---------------------------------------

if __name__ == '__main__':
    app.run(debug=True)