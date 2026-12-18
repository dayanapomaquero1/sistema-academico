
from flask import Flask, render_template, request, redirect, url_for
import os

app = Flask(__name__)

estudiantes = []

def evaluar(nombre, medio, fin, asistencia, recuperacion=None):
    promedio = round((medio + fin) / 2, 2)

    if asistencia < 70:
        return {
            "nombre": nombre, "medio": medio, "fin": fin,
            "asistencia": asistencia, "promedio": promedio,
            "recuperacion": recuperacion if recuperacion is not None else "-",
            "resultado": "Reprobado por faltas"
        }

    if promedio >= 7:
        resultado = "Aprobado"
    elif promedio < 4:
        resultado = "Reprobado por notas"
    else:
        if recuperacion is None:
            resultado = "Debe dar recuperación"
        else:
            if recuperacion >= 7:
                resultado = "Aprobado con recuperación"
            else:
                resultado = "Reprobado con recuperación"

    return {
        "nombre": nombre, "medio": medio, "fin": fin,
        "asistencia": asistencia, "promedio": promedio,
        "recuperacion": recuperacion if recuperacion is not None else "-",
        "resultado": resultado
    }

@app.route("/")
def index():
    total = len(estudiantes)
    aprobados = sum(1 for e in estudiantes if "Aprobado" in e["resultado"])
    reprobados = total - aprobados
    return render_template("index.html", estudiantes=estudiantes, total=total, aprobados=aprobados, reprobados=reprobados)

@app.route("/agregar", methods=["POST"])
def agregar():
    nombre = request.form.get("nombre")
    medio = float(request.form.get("medio"))
    fin = float(request.form.get("fin"))
    asistencia = float(request.form.get("asistencia"))
    rec_texto = request.form.get("recuperacion")
    recuperacion = float(rec_texto) if rec_texto else None
    estudiantes.append(evaluar(nombre, medio, fin, asistencia, recuperacion))
    return redirect(url_for("index"))

@app.route("/limpiar")
def limpiar():
    estudiantes.clear()
    return redirect(url_for("index"))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
