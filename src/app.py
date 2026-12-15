from flask import Flask, request

app = Flask(__name__)

@app.get("/quote")
def quote():
    hours = request.args.get('hours', type=int)
    if hours is None or hours < 0:
        return {"error": "El tiempo ha de ser un número positivo"}, 400
    price = hours * 200

    return {"price": price}