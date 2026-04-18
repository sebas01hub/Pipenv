from flask import Flask
import random

app = Flask(__name__)

@app.route("/")
def hello_world():
    moneda = random.randint(1,2)

    if moneda == 1:
        resultado = "Cara"
    else:
        resultado = "Cruz"

    return f'<h1>Tu moneda salio en: {resultado}</h1>'

app.run(debug=True)