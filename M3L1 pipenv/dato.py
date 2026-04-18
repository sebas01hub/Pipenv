from flask import Flask
import random

app = Flask(__name__)

@app.route("/")
def inicio():
    return '''
        <h1>El estudio de la dependencia tecnológica 
        es una de las áreas más relevantes de la investigación 
        científica moderna</h1>
        <a href="/datos">
            <button>Mas info</button>
        </a>
    '''

@app.route("/datos")
def lanzar_moneda():
    datos = random.randint(1, 3)

    if datos == 1:
        dato = "Según un estudio de 2019, más del 60% de " \
        "las personas responden a mensajes de trabajo en sus " \
        "smartphones en los 15 minutos siguientes a salir del trabajo"

    elif datos == 2:
        dato = "La mayoría de las personas que sufren adicción " \
        "tecnológica experimentan un fuerte estrés cuando se encuentran" \
        " fuera del área de cobertura de la red o no pueden utilizar " \
        "sus dispositivos"

    else:
        dato = "Las redes sociales tienen aspectos positivos y " \
        "negativos, y debemos ser conscientes de ambos cuando " \
        "utilicemos estas plataformas"

    return f'<h1>Tu moneda salió en: {dato}</h1><br><a href="/">Volver</a>'

app.run(debug=True)