import sqlite3

def neural_prediction(age, glucose, bp):

    score = 0

    if glucose > 140:
        score += 1

    if age > 60:
        score += 1

    if bp > 140:
        score += 1

    if score >= 2:
        return "High Risk"

    return "Low Risk"


def rule_engine(age, glucose, bp):

    conn = sqlite3.connect("neuro_symbolic.db")
    cursor = conn.cursor()

    cursor.execute("SELECT condition, result FROM rules")
    rules = cursor.fetchall()

    for rule in rules:

        condition, result = rule

        if "glucose > 140" in condition and glucose > 140:
            return result

        if "age > 60" in condition and age > 60:
            return result

    return None


def hybrid_reasoning(age, glucose, bp):

    symbolic = rule_engine(age, glucose, bp)

    if symbolic:
        return symbolic

    return neural_prediction(age, glucose, bp)