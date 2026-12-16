from flask import Flask, render_template, request

app = Flask(__name__)

@app.route( ' / ' )
def inicio():
    return render_template('index.html')

if__name__== '-__main__' :
    app.run(debug=True)

PREGUNTAS = [
    {
        "tema": "Canvas",
        "pregunta": "¿Para qué sirve el elemento Canvas en HTML?",
        "opciones": ["Para dibujar gráficos y animaciones", "Para crear bases de datos", "Para escribir código Python", "Para controlar versiones"],
        "correcta": 0,
        "explicacion": "Canvas permite dibujar gráficos, figuras y animaciones usando JavaScript."
    },
    {
        "tema": "Base de datos",
        "pregunta": "¿Qué es una base de datos?",
        "opciones": ["Un programa para editar imágenes", "Un conjunto organizado de información", "Un lenguaje de programación", "Un navegador web"],
        "correcta": 1,
        "explicacion": "Una base de datos almacena y organiza información para poder consultarla y modificarla."
    },
    {
        "tema": "Neon",
        "pregunta": "¿Qué tecnología de base de datos utiliza Neon?",
        "opciones": ["MySQL", "MongoDB", "PostgreSQL", "SQLite"],
        "correcta": 2,
        "explicacion": "Neon ofrece bases de datos PostgreSQL alojadas en la nube."
    },
    {
        "tema": "GitHub",
        "pregunta": "¿Para qué se utiliza principalmente GitHub?",
        "opciones": ["Para diseñar imágenes", "Para alojar y compartir repositorios de código", "Para crear hojas de cálculo", "Para reemplazar Python"],
        "correcta": 1,
        "explicacion": "GitHub permite alojar repositorios y colaborar con otras personas en proyectos."
    },
    {
        "tema": "JavaScript",
        "pregunta": "¿Qué es JavaScript?",
        "opciones": ["Un sistema operativo", "Una base de datos", "Un lenguaje de programación", "Un editor de texto"],
        "correcta": 2,
        "explicacion": "JavaScript es un lenguaje que permite agregar interactividad a las páginas web."
    },
    {
        "tema": "Jinja2",
        "pregunta": "¿Qué es Jinja2?",
        "opciones": ["Un motor de plantillas para Python", "Un sistema de control de versiones", "Una base de datos", "Un lenguaje de estilos"],
        "correcta": 0,
        "explicacion": "Jinja2 permite generar HTML dinámico usando variables, condiciones y ciclos."
    },
    {
        "tema": "Git",
        "pregunta": "¿Para qué sirve el comando git commit?",
        "opciones": ["Para abrir una página web", "Para guardar cambios en el historial del repositorio", "Para instalar Flask", "Para crear una base de datos"],
        "correcta": 1,
        "explicacion": "git commit registra en el historial los cambios que previamente se prepararon con git add."
    },
    {
        "tema": "Flask",
        "pregunta": "¿Qué es Flask?",
        "opciones": ["Un framework web de Python", "Un lenguaje de programación", "Un motor de base de datos", "Un navegador"],
        "correcta": 0,
        "explicacion": "Flask es un framework ligero de Python que permite crear aplicaciones web."
    }
]

@app.route("/")
def inicio():
    # No enviamos las respuestas correctas al navegador antes de terminar.
    preguntas_publicas = [
        {"tema": p["tema"], "pregunta": p["pregunta"], "opciones": p["opciones"]}
        for p in PREGUNTAS
    ]
    return render_template("index.html", preguntas=preguntas_publicas)

@app.route("/calificar", methods=["POST"])
def calificar():
    nombre = request.form.get("nombre", "").strip()
    if not nombre:
        nombre = "Estudiante"

    puntos = 0
    revision = []

    for i, pregunta in enumerate(PREGUNTAS):
        respuesta = request.form.get(f"pregunta{i}")
        try:
            seleccion = int(respuesta)
        except (TypeError, ValueError):
            seleccion = -1

        es_correcta = seleccion == pregunta["correcta"]
        if es_correcta:
            puntos += 1

        texto_respuesta = (
            pregunta["opciones"][seleccion]
            if 0 <= seleccion < len(pregunta["opciones"])
            else "Sin responder"
        )

        revision.append({
            "tema": pregunta["tema"],
            "pregunta": pregunta["pregunta"],
            "respuesta_usuario": texto_respuesta,
            "respuesta_correcta": pregunta["opciones"][pregunta["correcta"]],
            "correcta": es_correcta,
            "explicacion": pregunta["explicacion"]
        })

    calificacion = puntos / len(PREGUNTAS) * 10

    return render_template(
        "resultado.html",
        nombre=nombre,
        puntos=puntos,
        total=len(PREGUNTAS),
        calificacion=calificacion,
        revision=revision
    )
