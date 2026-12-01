import math

import re

from flask import Flask, jsonify, redirect, url_for, render_template, flash, request, abort
import db

app = Flask(__name__)
app.secret_key = "clave_secreta_academico"

@app.route('/')
def inicio():
    return redirect(url_for("listar_carreras"))

@app.route('/carreras', methods=['GET'])
def listar_carreras():
    carreras = db.listar_carreras()
    return render_template("carreras/lista.html", carreras = carreras)

@app.route('/carreras/<int:id>', methods=['GET'])
def detalle_carrera(id):
    carrera = db.listar_carrera_id(id)
    if carrera is None:
        abort(404)
    estudiantes = db.listar_estudiantes_de_carrera(id)
    return render_template("carreras/detalle.html", carrera = carrera, estudiantes = estudiantes)

@app.route('/carreras/nueva', methods=['GET', 'POST'])
def crear_carrera():
    if request.method == 'POST':
        nombre = request.form.get('nombre', "").strip()
        descripcion = request.form.get('descripcion', "").strip()
        carrera = {'nombre' : nombre, 'descripcion' : descripcion}

        if not nombre:
            flash("El nombre de la carrera es obligatorio", "danger")
            return render_template("carreras/form.html", carrera = carrera)
        if len(nombre) > 100 or len(descripcion) >255:
            flash("Se excedio la longitud maxima (nombre = 100, descripcion = 255)", "danger")
            return render_template("carreras/form.html", carrera = carrera)
        if db.existe_nombre_carrera(nombre):
            flash("La carrera ya existe", "danger")
            return render_template("carreras/form.html", carrera = carrera)

        db.crear_carrera(nombre, descripcion)
        flash("carrera creada correctamente","success")
        return redirect(url_for("listar_carreras"))
    return render_template("carreras/form.html", carrera = {})

@app.route('/carreras/<int:id>/editar', methods=['GET', 'POST'])
def editar_carrera(id):
    carrera = db.listar_carrera_id(id)
    if carrera is None:
        abort(404)

    if request.method == 'POST':
        nombre = request.form.get('nombre', "").strip()
        descripcion = request.form.get('descripcion', "").strip()

        carrera["nombre"] = nombre
        carrera["descripcion"] = descripcion

        if not nombre:
            flash("El nombre de la carrera es obligatorio", "danger")
            return render_template("carreras/form.html", carrera = carrera)
        if len(nombre) > 100 or len(descripcion) >255:
            flash("Se excedio la longitud maxima (nombre:100, descripcion: 255)", "danger")
            return render_template("carreras/form.html", carrera = carrera)
        if db.existe_nombre_carrera(nombre, exclude_id=id):
            flash("La carrera ya existe", "danger")
            return render_template("carreras/form.html", carrera = carrera)

        db.editar_carrera(id, nombre, descripcion)
        flash("edicion de carrera completada", "success")
        return redirect(url_for("listar_carreras"))
    return render_template("carreras/form.html", carrera = carrera)

@app.route('/carreras/<int:id>/eliminar', methods=['POST'])
def eliminar_carrera():
    if db.listar_carrera_id(id) is None:
        abort(404)

    if db.estudiantes_por_carrera(carrera_id) > 0:
        flash("La carrera aun contien estudiantes en curso", "danger")
        return redirect(url_for("listar_carreras"))

    db.eliminar_carrera(id)
    flash("carrera eliminada correctamente", "success")
    return redirect(url_for("listar_carreras"))

@app.route('/estudiantes', methods=['GET'])
def listar_estudiantes():
    busqueda = request.args.get('q', "").strip()
    carrera_raw = request.args.get('carrera_id', "").strip()
    carrera_id = int(carrera_raw) if carrera_raw.isdigit() else ""

    pagina_raw = request.args.get('page', "1")
    pagina = int(pagina_raw) if pagina_raw.isdigit() and int(pagina_raw) > 0 else 1
    por_pagina = 5

    total_registros = db.contar_estudiantes(busqueda, carrera_id)
    total_paginas = max(1, math.ceil(total_registros/por_pagina))
    if pagina > total_paginas:
        pagina = total_paginas

    estudiantes = db.buscar_estudiantes(busqueda, carrera_id, pagina, por_pagina)
    carreras = db.listar_carreras()

    return render_template("estudiantes/lista.html", estudiantes = estudiantes, carreras = carreras,  pagina = pagina, carrera_id = carrera_id, total_paginas = total_paginas)

@app.route('/estudiantes/nuevo', methods=['GET', 'POST'])
def crear_estudiante():
    carreras = db.listar_carreras()

    if request.method == 'POST':
        nombre = request.form.get('nombre', "").strip()
        apellido = request.form.get('apellido', "").strip()
        correo = request.form.get('correo', "").strip()
        carrera_id = request.form.get('carrera_id', "").strip()

        estudiante = {
            "nombre": nombre,
            "apellido": apellido,
            "correo": correo,
            "carrera_id": int(carrera_id) if carrera_id.isdigit() else ""
        }

        if not nombre or not apellido or not correo or not carrera_id:
            flash("campos incompletes", "danger")
            return render_template("estudiantes/form.html", carreras =carreras, estudiante = estudiante)
        if len(nombre) > 80 or len(apellido) > 80 or len(correo) > 120:
            flash("se excedio la longitud maxima(nombre: 80, apellido: 80, correo: 120)", "danger")
            return render_template("estudiantes/form.html", carreras = carreras, estudiante = estudiante)
        if db.existe_correo_estudiante(correo):
            flash("El estudiante ya esta registrado", "danger")
            return render_template("estudiantes/form.html",carreras = carreras, estudiante = estudiante)
        if not re.match(r"^[\w\.-]+@[\w\.-]+\.\w{2,}$", correo):
            flash("El formato del correo electrónico no es válido.", "danger")
            return render_template("estudiantes/form.html", carreras=carreras, estudiante=estudiante)
        if not carrera_id.isdigit() or db.listar_carrera_id(int(carrera_id)) is None:
            flash("la carrera seleccionada no existe","danger")
            return render_template("estudiantes/form.html", carreras = carreras, estudiante = estudiante)

        db.crear_estudiante(nombre, apellido, correo, carrera_id)
        flash("estudiante registrado correctamente", "success")
        return redirect(url_for("listar_estudiantes"))

    return render_template("estudiantes/form.html", carreras = carreras, estudiante = {})

@app.route('/estudiantes/<int:id>/editar', methods=['GET', 'POST'])
def editar_estudiante(id):
    estudiante = db.listar_estudiante_id(id)
    if estudiante is None:
        abort(404)

    carreras = db.listar_carreras()

    if request.method == 'POST':
        nombre = request.form.get('nombre', "").strip()
        apellido = request.form.get('apellido', "").strip()
        correo = request.form.get('correo', "").strip()
        carrera_id = request.form.get('carrera_id', "").strip()

        estudiante.update({
            "nombre": nombre,
            "apellido": apellido,
            "correo": correo,
            "carrera_id": int(carrera_id) if carrera_id.isdigit() else ""
        })


        if not nombre or not apellido or not correo or not carrera_id:
            flash("campos incompletes", "danger")
            return render_template("estudiantes/form.html", carreras = carreras, estudiante = estudiante)
        if len(nombre) > 80 or len(apellido) > 80 or len(correo) > 120:
            flash("Se excedio la longitud maxima(nombre:80, apellido: 80, correo: 120)", "danger")
            return render_template("estudiantes/form.html", carreras = carreras, estudiante = estudiante)
        if not re.match(r"^[\w\.-]+@[\w\.-]+\.\w{2,}$", correo):
            flash("El formato del correo electrónico no es válido.", "danger")
            return render_template("estudiantes/form.html", carreras=carreras, estudiante=estudiante)
        if db.existe_correo_estudiante(correo, exclude_id=id):
            flash("Existe otro estudiante registrado con ese correo", "danger")
            return render_template("estudiantes/form.html", carreras = carreras, estudiante = estudiante)
        if not carrera_id.isdigit() or db.listar_carrera_id(int(carrera_id)) is None:
            flash("La carrera seleccionada no existe", "danger")
            return render_template("estudiantes/form.html", carreras = carreras, estudiante = estudiante)

        db.editar_estudiante(nombre, apellido, correo, carrera_id, id)
        flash("estudiante registrado correctamente", "success")
        return redirect(url_for("listar_estudiantes"))

    return render_template("estudiantes/form.html", carreras = carreras, estudiante = estudiante)

@app.route('/estudiantes/<int:id>/eliminar', methods=['POST'])
def eliminar_estudiante(id):
    if db.listar_estudiante_id(id) is None:
        abort(404)

    db.eliminar_estudiante(id)
    flash("Estudiante eliminado correctamente", "success")
    return redirect(url_for("listar_estudiantes"))

@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404

if __name__ == '__main__':
    app.run(debug=True)